//! Example-replay mock of the AWBMS OpenAPI contract (ADR-0018 group A2, `SC-2`).
//!
//! This is pre-gate-9 verification tooling, not product code. The mock reads
//! the committed fixture `contracts/awbms/mock/examples.json`, which the
//! script `scripts/contracts-extract-examples.py` generates from the OpenAPI
//! document, and replays the documented examples:
//!
//! - the request method and path are matched against the OpenAPI path
//!   templates (`/api/v1/blog/posts/{postId}`); a literal segment beats a
//!   template parameter, and the query string is ignored;
//! - the example is chosen by the optional `Prefer: example=<name>` header,
//!   otherwise the first example of the operation (success statuses come
//!   first in the fixture);
//! - the example status and body are returned with the example's media type
//!   (`application/json` by default), the response headers that the contract
//!   declares for that response (`Cache-Control`, `X-Correlation-ID`,
//!   `Access-Control-Allow-Origin`, `Vary`, `Retry-After`, ...) with their
//!   documented example values, and the chosen name in the `x-mock-example`
//!   response header;
//! - an example without a body (the `204` of a CORS preflight, or of a delete)
//!   is answered with the status and the headers only;
//! - an unknown route, or a known path without that method, answers `404`
//!   with the contract's `ApiError` envelope (ADR-0018 group C1); an unknown
//!   example name answers `400` with the same envelope.
//!
//! # Limits (`RR-16`)
//!
//! The mock replays documented examples; it does not simulate the service. It
//! is **not an authentication oracle**: it never reads `Authorization` or any
//! other credential and does not check that a request is well formed, so a
//! request with no credential still receives the success example. An error
//! scenario (`401`, `403`, `429`, `503`, ...) is chosen by the caller with
//! `Prefer: example=<name>`. Header values are the fixed examples of the
//! contract: `Access-Control-Allow-Origin` is not derived from the request
//! `Origin`. The router has no listener of its own; when it is served on a
//! port, bind it to loopback only.

use std::{collections::BTreeMap, sync::Arc};

use axum::{
    Router,
    body::Body,
    extract::State,
    http::{HeaderName, HeaderValue, Request, StatusCode, header},
    response::{IntoResponse, Response},
};
use serde::{Deserialize, de::Error as _};
use serde_json::{Value, json};

/// Name of the response header that reports which example was replayed.
const MOCK_EXAMPLE_HEADER: &str = "x-mock-example";

#[derive(Debug, Deserialize)]
struct Fixture {
    #[serde(rename = "notFound")]
    not_found: Canned,
    operations: Vec<Operation>,
}

#[derive(Debug, Deserialize)]
struct Canned {
    status: u16,
    body: Value,
    #[serde(default)]
    headers: BTreeMap<String, String>,
}

#[derive(Debug, Deserialize)]
struct Operation {
    method: String,
    path: String,
    examples: Vec<Example>,
}

#[derive(Debug, Deserialize)]
struct Example {
    name: String,
    status: u16,
    /// Absent for a response without a body.
    #[serde(rename = "contentType", default)]
    content_type: Option<String>,
    /// Absent for a response without a body.
    #[serde(default)]
    body: Option<Value>,
    #[serde(default)]
    headers: BTreeMap<String, String>,
}

fn is_parameter(segment: &str) -> bool {
    segment.len() > 2 && segment.starts_with('{') && segment.ends_with('}')
}

/// Number of literal segments matched, or `None` when the template does not
/// match the request path.
fn match_score(template: &str, path: &str) -> Option<usize> {
    let mut template_segments = template.split('/');
    let mut path_segments = path.split('/');
    let mut literals = 0;
    loop {
        match (template_segments.next(), path_segments.next()) {
            (None, None) => return Some(literals),
            (Some(want), Some(got)) if is_parameter(want) => {
                if got.is_empty() {
                    return None;
                }
            }
            (Some(want), Some(got)) if want == got => literals += 1,
            _ => return None,
        }
    }
}

impl Fixture {
    fn find(&self, method: &str, path: &str) -> Option<&Operation> {
        let mut best: Option<(usize, &Operation)> = None;
        for operation in self.operations.iter().filter(|op| op.method == method) {
            if let Some(score) = match_score(&operation.path, path) {
                // Strictly greater: on a tie the first (sorted) template wins.
                if best.is_none_or(|(current, _)| score > current) {
                    best = Some((score, operation));
                }
            }
        }
        best.map(|(_, operation)| operation)
    }

    /// Checks that every header of the fixture can be sent, so that the replay
    /// never has to drop one silently.
    fn validate(&self) -> Result<(), serde_json::Error> {
        validate_headers(&self.not_found.headers)?;
        for operation in &self.operations {
            for example in &operation.examples {
                validate_headers(&example.headers)?;
            }
        }
        Ok(())
    }

    fn canned(&self, status: StatusCode, body: &Value) -> Response {
        let headers = &self.not_found.headers;
        replay_response(status, Some(body), "application/json", headers, None)
    }

    fn api_error(&self, status: StatusCode, code: &str, message: &str) -> Response {
        let mut body = self.not_found.body.clone();
        body["error"] = json!({ "code": code, "message": message });
        self.canned(status, &body)
    }

    fn not_found(&self) -> Response {
        let status = StatusCode::from_u16(self.not_found.status).unwrap_or(StatusCode::NOT_FOUND);
        self.canned(status, &self.not_found.body)
    }
}

fn parse_header(name: &str, value: &str) -> Option<(HeaderName, HeaderValue)> {
    let name = HeaderName::from_bytes(name.as_bytes()).ok()?;
    let value = HeaderValue::from_str(value).ok()?;
    Some((name, value))
}

fn validate_headers(headers: &BTreeMap<String, String>) -> Result<(), serde_json::Error> {
    for (name, value) in headers {
        if parse_header(name, value).is_none() {
            let message = format!("fixture header `{name}` cannot be sent as an HTTP header");
            return Err(serde_json::Error::custom(message));
        }
    }
    Ok(())
}

/// Build the replayed response: status, optional JSON body with its media
/// type, the declared headers, and the name of the replayed example.
fn replay_response(
    status: StatusCode,
    body: Option<&Value>,
    content_type: &str,
    headers: &BTreeMap<String, String>,
    example: Option<&str>,
) -> Response {
    let mut response = match body {
        Some(body) => {
            let Ok(bytes) = serde_json::to_vec(body) else {
                return StatusCode::INTERNAL_SERVER_ERROR.into_response();
            };
            let content_type = HeaderValue::from_str(content_type)
                .unwrap_or_else(|_| HeaderValue::from_static("application/json"));
            (status, [(header::CONTENT_TYPE, content_type)], bytes).into_response()
        }
        None => status.into_response(),
    };
    for (name, value) in headers {
        if let Some((name, value)) = parse_header(name, value) {
            response.headers_mut().insert(name, value);
        }
    }
    if let Some(name) = example.and_then(|name| HeaderValue::from_str(name).ok()) {
        response
            .headers_mut()
            .insert(HeaderName::from_static(MOCK_EXAMPLE_HEADER), name);
    }
    response
}

/// Read `example=<name>` from the `Prefer` header values (RFC 7240 allows a
/// comma-separated list and quoted values).
fn preferred_example(request: &Request<Body>) -> Option<String> {
    request
        .headers()
        .get_all("prefer")
        .iter()
        .filter_map(|value| value.to_str().ok())
        .flat_map(|value| value.split(','))
        .find_map(|preference| {
            let (key, value) = preference.trim().split_once('=')?;
            key.trim()
                .eq_ignore_ascii_case("example")
                .then(|| value.trim().trim_matches('"').to_owned())
        })
}

async fn replay(State(fixture): State<Arc<Fixture>>, request: Request<Body>) -> Response {
    let Some(operation) = fixture.find(request.method().as_str(), request.uri().path()) else {
        return fixture.not_found();
    };
    let example = match preferred_example(&request) {
        Some(name) => match operation.examples.iter().find(|e| e.name == name) {
            Some(example) => example,
            None => {
                return fixture.api_error(
                    StatusCode::BAD_REQUEST,
                    "VALIDATION_FAILED",
                    "The requested mock example does not exist for this operation.",
                );
            }
        },
        None => match operation.examples.first() {
            Some(example) => example,
            None => return fixture.not_found(),
        },
    };
    let status = StatusCode::from_u16(example.status).unwrap_or(StatusCode::INTERNAL_SERVER_ERROR);
    replay_response(
        status,
        example.body.as_ref(),
        example
            .content_type
            .as_deref()
            .unwrap_or("application/json"),
        &example.headers,
        Some(&example.name),
    )
}

/// Build the example-replay mock router from the fixture JSON text.
///
/// `fixture_json` is the content of `contracts/awbms/mock/examples.json`. The
/// router answers every request itself (it is a fallback service), so it can be
/// served directly or driven in-process with `tower::ServiceExt::oneshot`.
///
/// # Errors
///
/// Returns the `serde_json` error when the text is not a valid fixture, or when
/// a header of the fixture cannot be sent as an HTTP header.
pub fn contract_mock_router(fixture_json: &str) -> Result<Router, serde_json::Error> {
    let fixture: Fixture = serde_json::from_str(fixture_json)?;
    fixture.validate()?;
    Ok(Router::new().fallback(replay).with_state(Arc::new(fixture)))
}

#[cfg(test)]
mod tests {
    use super::*;

    const FIXTURE: &str = r#"{
        "notFound": {"status": 404, "body": {"success": false, "error": {"code": "NOT_FOUND", "message": "x"}, "meta": {"requestId": "r"}}},
        "operations": [
            {"method": "GET", "path": "/a/{id}", "examples": [{"name": "param", "status": 200, "contentType": "application/json", "body": {"which": "param"}}]},
            {"method": "GET", "path": "/a/literal", "examples": [{"name": "literal", "status": 200, "contentType": "application/json", "body": {"which": "literal"}}]}
        ]
    }"#;

    const BODY_LESS: &str = r#"{
        "notFound": {"status": 404, "body": {}},
        "operations": [
            {"method": "OPTIONS", "path": "/p", "examples": [{"name": "no_body_204", "status": 204, "headers": {"Vary": "Origin"}}]}
        ]
    }"#;

    const BAD_HEADER_NAME: &str = r#"{
        "notFound": {"status": 404, "body": {}, "headers": {"bad name": "x"}},
        "operations": []
    }"#;

    const BAD_HEADER_VALUE: &str = r#"{
        "notFound": {"status": 404, "body": {}},
        "operations": [
            {"method": "GET", "path": "/p", "examples": [{"name": "n", "status": 200, "headers": {"X-A": "line\nbreak"}}]}
        ]
    }"#;

    fn fixture() -> Fixture {
        serde_json::from_str(FIXTURE).expect("inline fixture parses")
    }

    #[test]
    fn literal_segment_beats_template_parameter() {
        let fixture = fixture();
        let hit = |path: &str| fixture.find("GET", path).map(|op| op.path.as_str());
        assert_eq!(hit("/a/literal"), Some("/a/literal"));
        assert_eq!(hit("/a/other"), Some("/a/{id}"));
    }

    #[test]
    fn segment_count_method_and_empty_parameter_must_match() {
        let fixture = fixture();
        assert!(fixture.find("GET", "/a").is_none());
        assert!(fixture.find("GET", "/a/x/y").is_none());
        assert!(fixture.find("GET", "/a/").is_none());
        assert!(fixture.find("POST", "/a/x").is_none());
    }

    #[test]
    fn invalid_fixture_is_rejected() {
        assert!(contract_mock_router("{}").is_err());
    }

    #[test]
    fn body_headers_and_content_type_are_optional_in_an_example() {
        let fixture: Fixture = serde_json::from_str(BODY_LESS).expect("parses");
        let example = &fixture.operations[0].examples[0];
        assert!(example.body.is_none() && example.content_type.is_none());
        let vary = example.headers.get("Vary").map(String::as_str);
        assert_eq!(vary, Some("Origin"));
        assert!(fixture.not_found.headers.is_empty());
    }

    #[test]
    fn a_header_that_cannot_be_sent_is_rejected_when_the_router_is_built() {
        assert!(contract_mock_router(BAD_HEADER_NAME).is_err());
        assert!(contract_mock_router(BAD_HEADER_VALUE).is_err());
        assert!(contract_mock_router(BODY_LESS).is_ok());
    }
}
