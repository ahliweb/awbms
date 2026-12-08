//! Example-replay contract mock checks for the 15 AWCMS-Astro consumer paths
//! (ADR-0018 group A2, `SC-2`). In-process only: no network port, no database.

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

async fn call(method: &str, uri: &str, prefer: Option<&str>) -> (StatusCode, HeaderMap, Value) {
    let mut request = Request::builder().method(method).uri(uri);
    if let Some(prefer) = prefer {
        request = request.header("prefer", prefer);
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
    let body = serde_json::from_slice(&bytes).expect("the mock answers JSON");
    (status, headers, body)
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
