The models use the Kubernetes **v1.37.4** OpenAPI schema and Python SDK **37.0.3**.
`swagger.json` comes from:
https://raw.githubusercontent.com/kubernetes/kubernetes/v1.37.4/api/openapi-spec/swagger.json

After installing the development dependencies, regenerate and format the models:

```sh
make gen_source
poetry run pre-commit run --all-files
make test_unit
poetry run mypy apolo_kube_client tests
```

The generator uses the SDK's Python attribute names and preserves exports for older API versions.
It retains the older `V1alpha3DeviceTaintSelector` model to accept fields removed upstream.
Aggregated discovery models are excluded because Kubernetes omits them from this OpenAPI schema.
