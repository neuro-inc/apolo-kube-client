from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none


__all__ = ("V1beta1PodCertificateRequestSpec",)


class V1beta1PodCertificateRequestSpec(BaseConfiguredModel):
    """PodCertificateRequestSpec describes the certificate request.  All fields are immutable after creation."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.certificates.v1beta1.PodCertificateRequestSpec"
    )

    max_expiration_seconds: Annotated[
        int | None,
        Field(
            alias="maxExpirationSeconds",
            description="""maxExpirationSeconds is the maximum lifetime permitted for the certificate.

If omitted, kube-apiserver will set it to 86400(24 hours). kube-apiserver will reject values shorter than 3600 (1 hour).  The maximum allowable value is 7862400 (91 days).

The signer implementation is then free to issue a certificate with any lifetime *shorter* than MaxExpirationSeconds, but no shorter than 3600 seconds (1 hour).  This constraint is enforced by kube-apiserver. `kubernetes.io` signers will never issue certificates with a lifetime longer than 24 hours.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    node_name: Annotated[
        str,
        Field(
            alias="nodeName",
            description="""nodeName is the name of the node the pod is assigned to.""",
        ),
    ]

    node_uid: Annotated[
        str,
        Field(
            alias="nodeUID",
            description="""nodeUID is the UID of the node the pod is assigned to.""",
        ),
    ]

    pkix_public_key: Annotated[
        str | None,
        Field(
            alias="pkixPublicKey",
            description="""The PKIX-serialized public key the signer will issue the certificate to.

The key must be one of RSA3072, RSA4096, ECDSAP256, ECDSAP384, ECDSAP521, or ED25519. Note that this list may be expanded in the future.

Signer implementations do not need to support all key types supported by kube-apiserver and kubelet.  If a signer does not support the key type used for a given PodCertificateRequest, it must deny the request by setting a status.conditions entry with a type of "Denied" and a reason of "UnsupportedKeyType". It may also suggest a key type that it does support in the message field.

Deprecated: This field is replaced by StubPKCS10Request. If StubPKCS10Request is set, this field must be empty.  Signer implementations should extract the public key from the StubPKCS10Request field.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    pod_name: Annotated[
        str,
        Field(
            alias="podName",
            description="""podName is the name of the pod into which the certificate will be mounted.""",
        ),
    ]

    pod_uid: Annotated[
        str,
        Field(
            alias="podUID",
            description="""podUID is the UID of the pod into which the certificate will be mounted.""",
        ),
    ]

    proof_of_possession: Annotated[
        str | None,
        Field(
            alias="proofOfPossession",
            description="""A proof that the requesting kubelet holds the private key corresponding to pkixPublicKey.

It is contructed by signing the ASCII bytes of the pod's UID using `pkixPublicKey`.

kube-apiserver validates the proof of possession during creation of the PodCertificateRequest.

If the key is an RSA key, then the signature is over the ASCII bytes of the pod UID, using RSASSA-PSS from RFC 8017 (as implemented by the golang function crypto/rsa.SignPSS with nil options).

If the key is an ECDSA key, then the signature is as described by [SEC 1, Version 2.0](https://www.secg.org/sec1-v2.pdf) (as implemented by the golang library function crypto/ecdsa.SignASN1)

If the key is an ED25519 key, the the signature is as described by the [ED25519 Specification](https://ed25519.cr.yp.to/) (as implemented by the golang library crypto/ed25519.Sign).

Deprecated: This field is replaced by StubPKCS10Request. If StubPKCS10Request is set, this field must be empty.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    service_account_name: Annotated[
        str,
        Field(
            alias="serviceAccountName",
            description="""serviceAccountName is the name of the service account the pod is running as.""",
        ),
    ]

    service_account_uid: Annotated[
        str,
        Field(
            alias="serviceAccountUID",
            description="""serviceAccountUID is the UID of the service account the pod is running as.""",
        ),
    ]

    signer_name: Annotated[
        str,
        Field(
            alias="signerName",
            description="""signerName indicates the requested signer.

All signer names beginning with `kubernetes.io` are reserved for use by the Kubernetes project.  There is currently one well-known signer documented by the Kubernetes project, `kubernetes.io/kube-apiserver-client-pod`, which will issue client certificates understood by kube-apiserver.  It is currently unimplemented.""",
        ),
    ]

    stub_pkcs10_request: Annotated[
        str,
        Field(
            alias="stubPKCS10Request",
            description="""A PKCS#10 certificate signing request (DER-serialized) generated by Kubelet using the subject private key.

Most signer implementations will ignore the contents of the CSR except to extract the subject public key. The API server automatically verifies the CSR signature during admission, so the signer does not need to repeat the verification.  CSRs generated by kubelet are completely empty.

The subject public key must be one of RSA3072, RSA4096, ECDSAP256, ECDSAP384, ECDSAP521, or ED25519. Note that this list may be expanded in the future.

Signer implementations do not need to support all key types supported by kube-apiserver and kubelet.  If a signer does not support the key type used for a given PodCertificateRequest, it must deny the request by setting a status.conditions entry with a type of "Denied" and a reason of "UnsupportedKeyType". It may also suggest a key type that it does support in the message field.""",
        ),
    ]

    unverified_user_annotations: Annotated[
        dict[str, str],
        Field(
            alias="unverifiedUserAnnotations",
            description="""unverifiedUserAnnotations allow pod authors to pass additional information to the signer implementation.  Kubernetes does not restrict or validate this metadata in any way.

Entries are subject to the same validation as object metadata annotations, with the addition that all keys must be domain-prefixed. No restrictions are placed on values, except an overall size limitation on the entire field.

Signers should document the keys and values they support.  Signers should deny requests that contain keys they do not recognize.""",
            exclude_if=lambda v: v == {},
        ),
        BeforeValidator(_collection_if_none("{}")),
    ] = {}
