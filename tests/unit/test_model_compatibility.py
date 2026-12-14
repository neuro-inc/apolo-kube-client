import json
from pathlib import Path
from unittest.mock import AsyncMock, Mock

import pytest
from pydantic import ValidationError
from yarl import URL

from apolo_kube_client import (
    V1alpha1ClusterTrustBundle,
    V1alpha3DeviceTaintSelector,
    V1beta1IPAddress,
    V1ConfigMap,
    V1Deployment,
    V1PodList,
    V1PodStatus,
    V1Secret,
    _models,
)
from apolo_kube_client._core_v1 import CoreV1Api


async def test_list_pods_with_allocated_resources() -> None:
    status = {
        "phase": "Running",
        "allocatedResources": {"cpu": "100m", "memory": "50Mi"},
        "resources": {
            "requests": {"cpu": "79m", "memory": "50Mi"},
            "limits": {"cpu": "1", "memory": "1Gi"},
        },
    }
    response = AsyncMock()
    response.json.return_value = {
        "kind": "PodList",
        "apiVersion": "v1",
        "items": [{"metadata": {"name": "monitoring"}, "status": status}],
    }
    core = Mock()
    core.base_url = URL("https://kubernetes.example")
    core.request.return_value = AsyncMock()
    core.request.return_value.__aenter__.return_value = response

    pods = await CoreV1Api(core).pod.get_list(all_namespaces=True)

    assert pods.items[0].status.allocated_resources == status["allocatedResources"]
    assert pods.items[0].status.resources.requests["cpu"] == "79m"
    assert pods.items[0].status.model_dump(mode="json") == status


def test_kubernetes_137_pod_status() -> None:
    payload = {
        "nodeAllocatableResourceClaimStatuses": [
            {"resourceClaimName": "cpu-claim", "containers": ["worker"]}
        ],
        "volumeHealth": [
            {
                "name": "data",
                "healthConditions": [{"reason": "IOError", "status": "Degraded"}],
            }
        ],
    }
    status = V1PodStatus.model_validate(payload)
    assert status.node_allocatable_resource_claim_statuses[0].resource_claim_name == (
        "cpu-claim"
    )
    assert status.volume_health[0].name == "data"
    assert status.model_dump(mode="json") == payload


@pytest.mark.parametrize(
    "resources", [{}, {"allocatedResources": None, "resources": None}]
)
def test_older_pod_status(resources: dict[str, object]) -> None:
    pods = V1PodList.model_validate(
        {"items": [{"status": {"phase": "Running", **resources}}]}
    )
    assert pods.items[0].status.allocated_resources == {}
    assert pods.items[0].status.model_dump(mode="json") == {"phase": "Running"}


def test_sdk_python_names_and_older_api_exports() -> None:
    status = V1PodStatus.model_validate(
        {"hostIPs": [{"ip": "192.0.2.1"}], "podIPs": [{"ip": "192.0.2.2"}]}
    )
    assert status.host_ips[0].ip == "192.0.2.1"
    assert status.pod_ips[0].ip == "192.0.2.2"
    bundle = V1alpha1ClusterTrustBundle.model_validate(
        {"spec": {"trustBundle": "test-certificate"}}
    )
    assert bundle.api_version == "certificates.k8s.io/v1alpha1"
    assert V1beta1IPAddress().api_version == "networking.k8s.io/v1beta1"
    selector = V1alpha3DeviceTaintSelector.model_validate(
        {
            "deviceClassName": "gpu",
            "selectors": [{"cel": {"expression": "true"}}],
        }
    )
    assert selector.device_class_name == "gpu"
    assert selector.selectors[0].cel is not None
    assert selector.selectors[0].cel.expression == "true"


def test_base64_fields_keep_wire_strings() -> None:
    encoded = "aGVsbG8="
    secret = V1Secret.model_validate({"data": {"key": encoded}})
    config_map = V1ConfigMap.model_validate({"binaryData": {"key": encoded}})
    assert secret.model_dump(mode="json")["data"] == {"key": encoded}
    assert config_map.model_dump(mode="json")["binaryData"] == {"key": encoded}


def test_deployment_requires_spec() -> None:
    with pytest.raises(ValidationError) as error:
        V1Deployment.model_validate({})
    assert [(item["loc"], item["type"]) for item in error.value.errors()] == [
        (("spec",), "missing")
    ]

    deployment = V1Deployment.model_validate(
        {
            "spec": {
                "selector": {"matchLabels": {"app": "worker"}},
                "template": {
                    "metadata": {"labels": {"app": "worker"}},
                    "spec": {"containers": [{"name": "worker", "image": "worker:1"}]},
                },
            }
        }
    )
    assert deployment.spec.template.spec is not None
    assert deployment.spec.template.spec.containers[0].name == "worker"


def test_generated_models_cover_upstream_properties() -> None:
    schema_path = Path(__file__).parents[2] / "scripts" / "swagger.json"
    definitions = json.loads(schema_path.read_text())["definitions"]
    for name in _models.__all__:
        model = getattr(_models, name)
        ref = getattr(model, "kubernetes_ref", None)
        if ref not in definitions:
            continue
        aliases = set()
        for field_name, field in model.model_fields.items():
            aliases.add(field.alias or field_name)
        missing = set(definitions[ref].get("properties", {})) - aliases
        assert not missing, (name, missing)
