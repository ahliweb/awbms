//! Example-replay contract mock checks for the 15 AWCMS-Astro consumer paths
//! (ADR-0018 group A2, `SC-2`). In-process only: no network port, no database.
//!
//! Besides the bodies, the mock replays the response headers that the contract
//! declares (`#135`, `SC-2` finding `U2`), answers the `204` of a CORS
//! preflight without a body, and states what it does not check (`RR-16`).

use awbms_verification::contract_mock::contract_mock_router;
use axum::{
    Router,
    body::{Body, to_bytes},
    http::{HeaderMap, Request, StatusCode, header},
};
use serde_json::Value;
use tower::ServiceExt;

const FIXTURE: &str = include_str!("../../../contracts/awbms/mock/examples.json");
const CONSUMER: &str =
    include_str!("../../../contracts/legacy/awcms/frozen/static/astro-consumer.json");
const README: &str = include_str!("../../../contracts/awbms/mock/README.md");

/// The consumer paths that a browser calls cross-origin: the anonymous
/// telemetry and newsletter writes. Each has a `POST` and a preflight `OPTIONS`.
const BROWSER_PATHS: [&str; 4] = [
    "/api/v1/analytics/collect",
    "/api/v1/newsletter/confirm",
    "/api/v1/newsletter/subscribe",
    "/api/v1/newsletter/unsubscribe",
];

/// The 16 success operations on the 15 consumer paths: 13 consumed operations
/// and 3 on the two committed paths (step 8 section 3.2). The preflight
/// `OPTIONS` operations are not listed: their `204` response carries no body.
const SUCCESS_OPERATIONS: [(&str, &str, u16); 16] = [
    ("POST", "/api/v1/analytics/collect", 202),
    ("GET", "/api/v1/blog/menus", 200),
    ("GET", "/api/v1/blog/posts", 200),
    ("GET", "/api/v1/blog/terms", 200),
    ("GET", "/api/v1/blog/widgets", 200),
    ("GET", "/api/v1/media/objects", 200),
    ("GET", "/api/v1/media/public-origin", 200),
    ("POST", "/api/v1/newsletter/confirm", 200),
    ("POST", "/api/v1/newsletter/subscribe", 200),
    ("POST", "/api/v1/newsletter/unsubscribe", 200),
    ("GET", "/api/v1/site-profile/composed", 200),
    ("GET", "/api/v1/site-search/query", 200),
    ("GET", "/api/v1/site-search/suggest", 200),
    ("GET", "/api/v1/access/machine-credentials", 200),
    ("POST", "/api/v1/access/machine-credentials", 201),
    ("GET", "/api/v1/auth/session", 200),
];

fn parse(text: &str) -> Value {
    serde_json::from_str(text).expect("committed JSON parses")
}

fn consumer_paths() -> Vec<String> {
    let consumer = parse(CONSUMER);
    ["consumed", "committed"]
        .iter()
        .flat_map(|key| consumer[*key].as_array().expect("array").iter())
        .map(|entry| entry["path"].as_str().expect("path").to_owned())
        .collect()
}

/// Operations of the fixture (read directly, not through the mock) on `path`.
fn fixture_operations(path: &str) -> Vec<Value> {
    parse(FIXTURE)["operations"]
        .as_array()
        .expect("operations")
        .iter()
        .filter(|operation| operation["path"] == path)
        .cloned()
        .collect()
}

fn mock() -> Router {
    contract_mock_router(FIXTURE).expect("fixture is valid")
}

async fn raw_call(
    method: &str,
    uri: &str,
    request_headers: &[(&str, &str)],
) -> (StatusCode, HeaderMap, Vec<u8>) {
    let mut request = Request::builder().method(method).uri(uri);
    for (name, value) in request_headers {
        request = request.header(*name, *value);
    }
    let response = mock()
        .oneshot(request.body(Body::empty()).expect("request"))
        .await
        .expect("the mock is infallible");
    let status = response.status();
    let headers = response.headers().clone();
    let bytes = to_bytes(response.into_body(), usize::MAX)
        .await
        .expect("body");
    (status, headers, bytes.to_vec())
}

async fn call(method: &str, uri: &str, prefer: Option<&str>) -> (StatusCode, HeaderMap, Value) {
    let mut request_headers = Vec::new();
    if let Some(value) = prefer {
        request_headers.push(("prefer", value));
    }
    let (status, headers, bytes) = raw_call(method, uri, &request_headers).await;
    let body = serde_json::from_slice(&bytes).expect("the mock answers JSON");
    (status, headers, body)
}

/// Text of a response header, `None` when it is absent.
fn header_text<'a>(headers: &'a HeaderMap, name: &str) -> Option<&'a str> {
    let name = name.to_ascii_lowercase();
    let value = headers.get(name.as_str())?;
    value.to_str().ok()
}

/// Every header of `declared` (a fixture `headers` object) must be present with
/// the same value. Returns how many were checked.
fn assert_declared_headers(headers: &HeaderMap, declared: &Value, what: &str) -> usize {
    let declared = declared.as_object().expect("headers object");
    for (name, value) in declared {
        let got = header_text(headers, name);
        assert_eq!(got, value.as_str(), "{what}: {name}");
    }
    declared.len()
}

/// Every example of every fixture operation on a consumer path, as
/// (method, path, example).
fn consumer_examples() -> Vec<(String, String, Value)> {
    let mut found = Vec::new();
    for path in consumer_paths() {
        for operation in fixture_operations(&path) {
            let method = operation["method"].as_str().expect("method").to_owned();
            for example in operation["examples"].as_array().expect("examples") {
                found.push((method.clone(), path.clone(), example.clone()));
            }
        }
    }
    found
}

/// Name of the example of `method path` with that status.
fn example_name(method: &str, path: &str, status: u64) -> String {
    fixture_operations(path)
        .iter()
        .filter(|operation| operation["method"] == method)
        .flat_map(|operation| operation["examples"].as_array().expect("examples").iter())
        .find(|example| example["status"].as_u64() == Some(status))
        .map(|example| example["name"].as_str().expect("name").to_owned())
        .unwrap_or_else(|| panic!("{method} {path}: no {status} example"))
}

/// A request path that matches the path template `template`.
fn concrete_path(template: &str) -> String {
    let mut concrete = String::new();
    let mut rest = template;
    while let Some(start) = rest.find('{') {
        let end = rest.find('}').expect("balanced braces");
        concrete.push_str(&rest[..start]);
        concrete.push_str("sample-value");
        rest = &rest[end + 1..];
    }
    concrete.push_str(rest);
    concrete
}

/// The envelope rule shared by every example: `success` follows the status;
/// a success carries `data`; an error carries `error.code` and `error.message`.
fn assert_envelope(status: u16, body: &Value, what: &str) {
    assert_eq!(
        body["success"],
        Value::Bool(status < 400),
        "{what}: success"
    );
    if status < 400 {
        assert!(body.get("data").is_some(), "{what}: success without data");
    } else {
        for field in ["code", "message"] {
            let value = body["error"][field].as_str().unwrap_or("");
            assert!(!value.is_empty(), "{what}: error.{field} missing");
        }
        assert!(
            body["meta"]["correlationId"].is_string(),
            "{what}: error without meta.correlationId"
        );
    }
}

#[test]
fn consumer_set_is_the_15_frozen_paths_with_a_success_example_each() {
    let paths = consumer_paths();
    assert_eq!(paths.len(), 15, "13 consumed + 2 committed paths");
    for path in &paths {
        let has_success = fixture_operations(path).iter().any(|operation| {
            operation["examples"]
                .as_array()
                .expect("examples")
                .iter()
                .any(|example| example["status"].as_u64().is_some_and(|s| s < 300))
        });
        assert!(has_success, "{path}: no 2xx example in the fixture");
    }
    for (_, path, _) in SUCCESS_OPERATIONS {
        assert!(
            paths.iter().any(|p| p == path),
            "{path}: not a consumer path"
        );
    }
    let listed: std::collections::BTreeSet<_> = SUCCESS_OPERATIONS
        .iter()
        .map(|(_, path, _)| *path)
        .collect();
    assert_eq!(
        listed.len(),
        15,
        "every consumer path has a success operation"
    );
}

#[tokio::test]
async fn default_example_is_replayed_for_every_consumer_operation() {
    for (method, path, status) in SUCCESS_OPERATIONS {
        let operation = fixture_operations(path)
            .into_iter()
            .find(|operation| operation["method"] == method)
            .unwrap_or_else(|| panic!("{method} {path}: not in the fixture"));
        let first = &operation["examples"][0];
        // A query string must not change the match.
        let (got_status, headers, body) = call(method, &format!("{path}?limit=1"), None).await;
        let what = format!("{method} {path}");
        assert_eq!(got_status.as_u16(), status, "{what}: status");
        assert_eq!(first["status"].as_u64(), Some(u64::from(status)), "{what}");
        assert_eq!(
            body, first["body"],
            "{what}: body equals the contract example"
        );
        assert_eq!(
            headers[header::CONTENT_TYPE],
            "application/json",
            "{what}: content type"
        );
        assert_envelope(status, &body, &what);
    }
}

#[tokio::test]
async fn every_named_example_on_the_consumer_paths_is_selectable() {
    let mut replayed = 0;
    for path in consumer_paths() {
        for operation in fixture_operations(&path) {
            let method = operation["method"].as_str().expect("method");
            for example in operation["examples"].as_array().expect("examples") {
                if example.get("body").is_none() {
                    // A body-less example is replayed by its own test.
                    continue;
                }
                let name = example["name"].as_str().expect("name");
                let status = u16::try_from(example["status"].as_u64().expect("status"))
                    .expect("status fits u16");
                let what = format!("{method} {path} example={name}");
                let (got_status, headers, body) = call(
                    method,
                    &path,
                    Some(&format!("return=representation, example={name}")),
                )
                .await;
                assert_eq!(got_status.as_u16(), status, "{what}: status");
                assert_eq!(body, example["body"], "{what}: body");
                assert_eq!(headers["x-mock-example"], name, "{what}: reported name");
                assert_envelope(status, &body, &what);
                replayed += 1;
            }
        }
    }
    assert!(replayed >= 15 * 2, "replayed only {replayed} examples");
}

#[tokio::test]
async fn unknown_routes_answer_the_api_error_envelope() {
    let not_found = parse(FIXTURE)["notFound"]["body"].clone();
    for (method, uri) in [
        ("GET", "/api/v1/does-not-exist"),
        ("GET", "/"),
        // Known path, method the contract does not document for it.
        ("DELETE", "/api/v1/blog/menus"),
        // Trailing slash is a different path.
        ("GET", "/api/v1/blog/menus/"),
    ] {
        let (status, _, body) = call(method, uri, None).await;
        assert_eq!(status, StatusCode::NOT_FOUND, "{method} {uri}");
        assert_eq!(body, not_found, "{method} {uri}: ApiError body");
        assert_eq!(body["error"]["code"], "NOT_FOUND");
        assert_envelope(404, &body, uri);
    }
}

#[tokio::test]
async fn unknown_example_name_answers_validation_failed() {
    let (status, _, body) =
        call("GET", "/api/v1/blog/menus", Some("example=no_such_example")).await;
    assert_eq!(status, StatusCode::BAD_REQUEST);
    assert_eq!(body["error"]["code"], "VALIDATION_FAILED");
    assert_envelope(400, &body, "unknown example");
}

#[tokio::test]
async fn path_templates_match_parameter_segments() {
    let fixture = parse(FIXTURE);
    let operation = fixture["operations"]
        .as_array()
        .expect("operations")
        .iter()
        .find(|operation| {
            operation["method"] == "GET"
                && operation["path"].as_str().is_some_and(|p| p.contains('{'))
        })
        .expect("the contract has a parameterised GET operation with an example");
    let template = operation["path"].as_str().expect("path");
    let mut concrete = String::new();
    let mut rest = template;
    while let Some(start) = rest.find('{') {
        let end = rest.find('}').expect("balanced braces");
        concrete.push_str(&rest[..start]);
        concrete.push_str("sample-value");
        rest = &rest[end + 1..];
    }
    concrete.push_str(rest);
    let (status, _, body) = call("GET", &concrete, None).await;
    let first = &operation["examples"][0];
    assert_eq!(
        u64::from(status.as_u16()),
        first["status"].as_u64().expect("status")
    );
    assert_eq!(body, first["body"], "{template} replayed for {concrete}");
}

#[tokio::test]
async fn declared_headers_are_replayed_on_every_consumer_example() {
    let mut checked = 0;
    for (method, path, example) in consumer_examples() {
        let name = example["name"].as_str().expect("name");
        let what = format!("{method} {path} example={name}");
        let prefer = format!("example={name}");
        let request_headers = [("prefer", prefer.as_str())];
        let (_, headers, _) = raw_call(&method, &path, &request_headers).await;
        checked += assert_declared_headers(&headers, &example["headers"], &what);
    }
    assert!(checked >= 15 * 4, "checked only {checked} headers");
}

#[tokio::test]
async fn browser_paths_replay_cors_headers_on_the_success_example() {
    let mut seen = 0;
    for (method, path, status) in SUCCESS_OPERATIONS {
        if !BROWSER_PATHS.contains(&path) {
            continue;
        }
        let what = format!("{method} {path}");
        let (got, headers, _) = call(method, path, None).await;
        assert_eq!(got.as_u16(), status, "{what}: status");
        let origin = header_text(&headers, "access-control-allow-origin");
        assert_eq!(origin, Some("https://news.example.test"), "{what}");
        let vary = header_text(&headers, "vary").unwrap_or_default();
        assert!(
            vary.contains("Origin") && vary.contains("Host"),
            "{what}: vary {vary}"
        );
        let correlation = header_text(&headers, "x-correlation-id");
        assert!(correlation.is_some(), "{what}: x-correlation-id");
        seen += 1;
    }
    assert_eq!(seen, BROWSER_PATHS.len(), "one POST per browser path");
}

#[tokio::test]
async fn preflight_answers_204_without_body_on_every_browser_path() {
    for path in BROWSER_PATHS {
        let what = format!("OPTIONS {path}");
        let has_post = SUCCESS_OPERATIONS
            .iter()
            .any(|(m, p, _)| *m == "POST" && *p == path);
        assert!(has_post, "{what}: the path has no POST operation");
        let (status, headers, bytes) = raw_call("OPTIONS", path, &[]).await;
        assert_eq!(status, StatusCode::NO_CONTENT, "{what}: status");
        assert!(bytes.is_empty(), "{what}: a preflight has no body");
        let content_type = headers.get(header::CONTENT_TYPE);
        assert!(content_type.is_none(), "{what}: content type");
        let replayed = header_text(&headers, "x-mock-example");
        assert_eq!(replayed, Some("no_body_204"), "{what}");
        let origin = header_text(&headers, "access-control-allow-origin");
        assert_eq!(origin, Some("https://news.example.test"), "{what}");
        let vary = header_text(&headers, "vary").unwrap_or_default();
        assert!(vary.contains("Origin"), "{what}: vary {vary}");
        // The documented refusal stays selectable.
        let (status, _, body) = call("OPTIONS", path, Some("example=not_found")).await;
        assert_eq!(status, StatusCode::NOT_FOUND, "{what}: refusal");
        assert_eq!(body["error"]["code"], "NOT_FOUND", "{what}: refusal");
    }
}

#[tokio::test]
async fn every_body_less_example_is_replayed_as_status_and_headers_only() {
    let fixture = parse(FIXTURE);
    let mut replayed = 0;
    for operation in fixture["operations"].as_array().expect("operations") {
        let method = operation["method"].as_str().expect("method");
        let path = concrete_path(operation["path"].as_str().expect("path"));
        for example in operation["examples"].as_array().expect("examples") {
            if example.get("body").is_some() {
                continue;
            }
            let name = example["name"].as_str().expect("name");
            let what = format!("{method} {path} example={name}");
            let prefer = format!("example={name}");
            let request_headers = [("prefer", prefer.as_str())];
            let (status, headers, bytes) = raw_call(method, &path, &request_headers).await;
            let expected = example["status"].as_u64().expect("status");
            assert_eq!(u64::from(status.as_u16()), expected, "{what}: status");
            assert!(bytes.is_empty(), "{what}: body");
            let content_type = headers.get(header::CONTENT_TYPE);
            assert!(content_type.is_none(), "{what}: content type");
            let replayed_name = header_text(&headers, "x-mock-example");
            assert_eq!(replayed_name, Some(name), "{what}");
            assert_declared_headers(&headers, &example["headers"], &what);
            replayed += 1;
        }
    }
    // 4 preflights, 6 deletions, sign-out and 2 account steps.
    assert!(replayed >= 13, "replayed only {replayed}");
}

#[tokio::test]
async fn error_examples_are_selected_by_prefer_with_their_declared_headers() {
    let mut statuses = std::collections::BTreeSet::new();
    for (method, path, example) in consumer_examples() {
        let status = example["status"].as_u64().expect("status");
        let (key, expected) = match status {
            401 => ("www-authenticate", "Bearer"),
            429 | 503 => ("retry-after", "7"),
            _ => continue,
        };
        let name = example["name"].as_str().expect("name");
        let what = format!("{method} {path} example={name}");
        let prefer = format!("example={name}");
        let request_headers = [("prefer", prefer.as_str())];
        let (got, headers, _) = raw_call(&method, &path, &request_headers).await;
        assert_eq!(u64::from(got.as_u16()), status, "{what}: status");
        let got_header = header_text(&headers, key);
        assert_eq!(got_header, Some(expected), "{what}: {key}");
        statuses.insert(status);
    }
    for status in [401, 429, 503] {
        assert!(statuses.contains(&status), "no {status} replayed");
    }
}

#[tokio::test]
async fn mock_made_errors_carry_the_not_found_headers() {
    let declared = parse(FIXTURE)["notFound"]["headers"].clone();
    assert_eq!(declared["Cache-Control"], "no-store");
    let (status, headers, _) = call("GET", "/api/v1/does-not-exist", None).await;
    assert_eq!(status, StatusCode::NOT_FOUND);
    assert_declared_headers(&headers, &declared, "unknown route");
    let (status, headers, _) = call("GET", "/api/v1/blog/menus", Some("example=nope")).await;
    assert_eq!(status, StatusCode::BAD_REQUEST);
    assert_declared_headers(&headers, &declared, "unknown example");
}

/// `RR-16`: the mock is not an authentication oracle. The contract requires a
/// session on this operation, yet the success example is replayed with no
/// credential and with a meaningless one; only `Prefer` selects the refusal.
#[tokio::test]
async fn credentials_are_not_checked_and_a_refusal_needs_prefer() {
    let path = "/api/v1/auth/session";
    let (status, _, _) = raw_call("GET", path, &[]).await;
    assert_eq!(status, StatusCode::OK, "no credential");
    let bogus = [("authorization", "Bearer not-a-token")];
    let (status, _, _) = raw_call("GET", path, &bogus).await;
    assert_eq!(status, StatusCode::OK, "a meaningless credential");
    let prefer = format!("example={}", example_name("GET", path, 401));
    let request_headers = [("prefer", prefer.as_str())];
    let (status, _, _) = raw_call("GET", path, &request_headers).await;
    assert_eq!(status, StatusCode::UNAUTHORIZED, "the refusal by Prefer");
    for statement in ["authentication oracle", "loopback", "Prefer: example="] {
        assert!(README.contains(statement), "missing: {statement}");
    }
}
