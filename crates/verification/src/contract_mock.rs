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
//! - the example status and body are returned as `application/json`, with the
//!   chosen name in the `x-mock-example` response header;
//! - an unknown route, or a known path without that method, answers `404`
//!   with the contract's `ApiError` envelope (ADR-0018 group C1); an unknown
//!   example name answers `400` with the same envelope.

use std::sync::Arc;

use axum::{
    Router,
    body::Body,
    extract::State,
    http::{HeaderName, HeaderValue, Request, StatusCode, header},
    response::{IntoResponse, Response},
};
use serde::Deserialize;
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
    #[serde(rename = "contentType")]
    content_type: String,
    body: Value,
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

    fn api_error(&self, status: StatusCode, code: &str, message: &str) -> Response {
        let mut body = self.not_found.body.clone();
        body["error"] = json!({ "code": code, "message": message });
        json_response(status, &body, "application/json", None)
    }

    fn not_found(&self) -> Response {
        let status = StatusCode::from_u16(self.not_found.status).unwrap_or(StatusCode::NOT_FOUND);
        json_response(status, &self.not_found.body, "application/json", None)
    }
}

fn json_response(
    status: StatusCode,
    body: &Value,
    content_type: &str,
    example: Option<&str>,
) -> Response {
    let Ok(bytes) = serde_json::to_vec(body) else {
        return StatusCode::INTERNAL_SERVER_ERROR.into_response();
    };
    let content_type = HeaderValue::from_str(content_type)
        .unwrap_or_else(|_| HeaderValue::from_static("application/json"));
    let mut response = (status, [(header::CONTENT_TYPE, content_type)], bytes).into_response();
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
    json_response(
        status,
        &example.body,
        &example.content_type,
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
/// Returns the `serde_json` error when the text is not a valid fixture.
pub fn contract_mock_router(fixture_json: &str) -> Result<Router, serde_json::Error> {
    let fixture: Fixture = serde_json::from_str(fixture_json)?;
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
}
