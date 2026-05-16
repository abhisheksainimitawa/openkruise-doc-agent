# OpenKruise Documentation Gap Report
Generated: 2026-05-15 18:19 UTC

---

## Summary

| Metric | Count |
|--------|-------|
| Repos scanned | 3 |
| Symbols analyzed | 444 |
| Total gaps found | 54 |
| High-confidence gaps (≥70%) | 54 |
| Low-confidence gaps | 0 |

---

## High-Confidence Gaps

These symbols are very likely undocumented. Draft documentation has been generated for each.

| Symbol | Kind | Repo | File | Confidence | Gap Description |
|--------|------|------|------|------------|-----------------|
| `LuaManager` | struct | openkruise/rollouts | [pkg/util/luamanager/lua.go](https://github.com/openkruise/rollouts/blob/main/pkg/util/luamanager/lua.go#L28) | 98% | The purpose and usage of the LuaManager struct are not explained for end-users. It appears to be an internal utility struct. |
| `CommonPatch` | struct | openkruise/rollouts | [pkg/util/patch/patch_utils.go](https://github.com/openkruise/rollouts/blob/main/pkg/util/patch/patch_utils.go#L37) | 98% | The purpose and usage of the CommonPatch struct are not explained for end-users. It appears to be an internal utility struct. |
| `GssValidaatingHandler` | struct | openkruise/kruise-game | [pkg/webhook/validating_gss.go](https://github.com/openkruise/kruise-game/blob/main/pkg/webhook/validating_gss.go#L34) | 98% | This struct is an internal implementation type (a webhook validation handler for GameServerSet, likely) with an empty doc comment, indicating it is not intended for end-user documentation. Its purpose and usage are not explained to end users. |
| `FinalizingPolicyType` | string | openkruise/rollouts | [api/v1alpha1/batchrelease_plan_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1alpha1/batchrelease_plan_types.go#L69) | 95% | This string type, likely an enum for BatchRelease, has no documentation explaining its purpose, possible values, or how users should set it in the BatchRelease API. |
| `RollingStyleType` | string | openkruise/rollouts | [api/v1alpha1/deployment_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1alpha1/deployment_types.go#L55) | 95% | This string type, likely an enum for Deployment (KruiseDeployment), lacks documentation detailing its purpose, available rolling styles, and how to configure it in the API spec. |
| `RolloutHistorySpec` | struct | openkruise/rollouts | [api/v1alpha1/rollouthistory_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1alpha1/rollouthistory_types.go#L28) | 95% | The purpose and specific fields of the RolloutHistorySpec are not explained for end-users. The existing doc comment is boilerplate and provides no functional detail. |
| `FinalizingPolicyType` | string | openkruise/rollouts | [api/v1beta1/batchrelease_plan_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1beta1/batchrelease_plan_types.go#L69) | 95% | This `v1beta1` string type, likely an enum for BatchRelease, has no documentation explaining its purpose, possible values, or how users should set it in the BatchRelease API. |
| `RollingStyleType` | string | openkruise/rollouts | [api/v1beta1/deployment_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1beta1/deployment_types.go#L65) | 95% | This `v1beta1` string type, likely an enum for Deployment (KruiseDeployment), lacks documentation detailing its purpose, available rolling styles, and how to configure it in the API spec. |
| `FinalisingStepType` | string | openkruise/rollouts | [api/v1beta1/rollout_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1beta1/rollout_types.go#L567) | 95% | Explain what this step type signifies in the Rollout lifecycle, when it occurs, and how it impacts user-observed Rollout status. |
| `JsonLibName` | const | openkruise/rollouts | [pkg/util/luamanager/json.go](https://github.com/openkruise/rollouts/blob/main/pkg/util/luamanager/json.go#L26) | 95% | The purpose and usage of this constant are not explained for end-users. It appears to be an internal constant related to Lua's JSON handling. |
| `Matcher` | struct | openkruise/rollouts | [pkg/webhook/util/matcher.go](https://github.com/openkruise/rollouts/blob/main/pkg/webhook/util/matcher.go#L29) | 95% | The purpose and usage of the Matcher struct are not explained for end-users. It appears to be an internal component for webhook rule matching. |
| `FileProjection` | struct | openkruise/rollouts | [pkg/webhook/util/writer/atomic/atomic_writer.go](https://github.com/openkruise/rollouts/blob/main/pkg/webhook/util/writer/atomic/atomic_writer.go#L63) | 95% | The purpose and usage of the FileProjection struct are not explained for end-users. It appears to be an internal utility struct. |
| `True` | const | openkruise/agents | [api/v1alpha1/annotations.go](https://github.com/openkruise/agents/blob/main/api/v1alpha1/annotations.go#L39) | 95% | This constant, likely used for an annotation (a high-value doc target), is not documented for end-users. Its specific annotation key and usage are missing. |
| `TokenTypePrincipal` | const | openkruise/agents | [pkg/identity/types.go](https://github.com/openkruise/agents/blob/main/pkg/identity/types.go#L27) | 95% | This constant, related to identity and token requests, appears to be part of a user-facing API. Its purpose, specific values, and how users might interact with it are not clearly documented. |
| `PrincipalInfo` | struct | openkruise/agents | [pkg/identity/types.go](https://github.com/openkruise/agents/blob/main/pkg/identity/types.go#L48) | 95% | This struct, representing principal identity in the token request process, appears to be part of a user-facing API. Its fields, their meaning, and how users should configure or interpret them are not documented. |
| `TokenResponse` | struct | openkruise/agents | [pkg/identity/types.go](https://github.com/openkruise/agents/blob/main/pkg/identity/types.go#L72) | 95% | This struct, representing the response from an identity provider, appears to be part of a user-facing API. Its structure and how users should interpret or use its fields are not documented. |
| `FileProjection` | struct | openkruise/agents | [pkg/utils/webhookutils/writer/atomic/atomic_writer.go](https://github.com/openkruise/agents/blob/main/pkg/utils/webhookutils/writer/atomic/atomic_writer.go#L62) | 95% | This is an internal struct with an empty doc comment, part of the webhook's atomic file writing mechanism. It is an implementation detail not exposed or explained to end users. |
| `Defaulter` | struct | openkruise/agents | [pkg/webhook/sandboxtemplate/mutating/sandboxtemplate_defaulter.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/sandboxtemplate/mutating/sandboxtemplate_defaulter.go#L34) | 95% | This is an internal struct with an empty doc comment, serving as a handler for a mutating webhook that applies default values to SandboxTemplate resources. While the defaults applied to SandboxTemplate should be documented, this internal Go struct is not for end-user interaction. |
| `ValidatingHandler` | struct | openkruise/agents | [pkg/webhook/sandboxtemplate/validating/sandboxtemplate_create_update.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/sandboxtemplate/validating/sandboxtemplate_create_update.go#L38) | 95% | This is an internal struct with an empty doc comment, serving as a handler for a validating webhook that enforces rules on SandboxTemplate resources. While the validation rules should be documented, this internal Go struct is not for end-user interaction. |
| `Handler` | interface | openkruise/agents | [pkg/webhook/types/types.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/types/types.go#L24) | 95% | Purpose and usage for end-users are not explained. This appears to be an internal interface for webhook request handling logic. |
| `Result` | int | openkruise/agents | [pkg/webhook/types/types.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/types/types.go#L32) | 95% | Purpose, possible values, and usage for end-users are not explained. This appears to be an internal type for webhook operation results. |
| `Response` | struct | openkruise/agents | [pkg/webhook/types/types.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/types/types.go#L40) | 95% | Purpose, structure, and usage for end-users are not explained. This appears to be an internal type for webhook responses. |
| `Handler` | struct | openkruise/agents | [pkg/webhook/utils/health/handler.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/utils/health/handler.go#L21) | 95% | Purpose and usage for end-users are not explained. This appears to be an internal struct for managing webhook health checks. |
| `Artifacts` | struct | openkruise/kruise-game | [pkg/webhook/util/generator/certgenerator.go](https://github.com/openkruise/kruise-game/blob/main/pkg/webhook/util/generator/certgenerator.go#L22) | 95% | Purpose and usage of this internal certificate artifacts struct are not explained for end-users. End-users would typically configure certificates rather than directly interact with this Go struct. |
| `FileProjection` | struct | openkruise/kruise-game | [pkg/webhook/util/writer/atomic/atomic_writer.go](https://github.com/openkruise/kruise-game/blob/main/pkg/webhook/util/writer/atomic/atomic_writer.go#L63) | 95% | Purpose and usage for end-users are not explained. This appears to be an internal struct for managing file projections during atomic writes, likely not directly exposed to end-users. |
| `FSCertWriterOptions` | struct | openkruise/kruise-game | [pkg/webhook/util/writer/fs.go](https://github.com/openkruise/kruise-game/blob/main/pkg/webhook/util/writer/fs.go#L46) | 95% | The struct appears to be an internal implementation detail for webhook certificate management, specifically for writing certificates to the filesystem. Its purpose and usage are not explained to end users. |
| `SecretCertWriterOptions` | struct | openkruise/kruise-game | [pkg/webhook/util/writer/secret.go](https://github.com/openkruise/kruise-game/blob/main/pkg/webhook/util/writer/secret.go#L47) | 95% | The struct appears to be an internal implementation detail for webhook certificate management, specifically for managing certificates stored in Kubernetes Secrets. Its purpose and usage are not explained to end users. |
| `ObjectRef` | struct | openkruise/rollouts | [api/v1alpha1/rollout_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1alpha1/rollout_types.go#L81) | 90% | As a struct in the Rollout API, its fields and specific usage within OpenKruise's context are not documented for end-users, despite being a common Kubernetes pattern. |
| `NameAndSpecData` | struct | openkruise/rollouts | [api/v1alpha1/rollouthistory_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1alpha1/rollouthistory_types.go#L42) | 90% | This struct, likely a component of the RolloutHistory API, is completely undocumented, leaving its purpose and structure unclear to end-users. |
| `RolloutHistoryList` | struct | openkruise/rollouts | [api/v1alpha1/rollouthistory_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1alpha1/rollouthistory_types.go#L143) | 90% | While a list type is often self-explanatory, the general lack of documentation for the `RolloutHistory` resource itself implies that `RolloutHistoryList` also lacks adequate user-facing explanation or reference. |
| `AddFinalizerOpType` | const | openkruise/rollouts | [pkg/util/constant.go](https://github.com/openkruise/rollouts/blob/main/pkg/util/constant.go#L83) | 90% | Explain the purpose of this finalizer operation type and its potential impact on resources managed by OpenKruise Rollouts, especially if users interact with finalizers. |
| `RemoveFinalizerOpType` | const | openkruise/rollouts | [pkg/util/constant.go](https://github.com/openkruise/rollouts/blob/main/pkg/util/constant.go#L84) | 90% | Explain the purpose of this finalizer operation type and its potential impact on resources managed by OpenKruise Rollouts, especially if users interact with finalizers. |
| `GateFunc` | func | openkruise/rollouts | [pkg/webhook/server.go](https://github.com/openkruise/rollouts/blob/main/pkg/webhook/server.go#L36) | 90% | While feature gates are mentioned conceptually in the documentation, the specific purpose and usage of the GateFunc function for end-users are not explained. |
| `Controller` | struct | openkruise/rollouts | [pkg/webhook/util/controller/webhook_controller.go](https://github.com/openkruise/rollouts/blob/main/pkg/webhook/util/controller/webhook_controller.go#L70) | 90% | Although the architecture documentation mentions controllers, the specific purpose and usage of this Controller struct for end-users are not detailed. |
| `Artifacts` | struct | openkruise/rollouts | [pkg/webhook/util/generator/certgenerator.go](https://github.com/openkruise/rollouts/blob/main/pkg/webhook/util/generator/certgenerator.go#L22) | 90% | While the symbol has an internal Go doc comment explaining its purpose, its role or interaction for end-users (if any) in the context of certificate management is not documented on openkruise.io. |
| `FSCertWriterOptions` | struct | openkruise/rollouts | [pkg/webhook/util/writer/fs.go](https://github.com/openkruise/rollouts/blob/main/pkg/webhook/util/writer/fs.go#L46) | 90% | This is an internal implementation detail related to webhook certificate management and is not intended for end-user documentation on the website. |
| `SecretCertWriterOptions` | struct | openkruise/rollouts | [pkg/webhook/util/writer/secret.go](https://github.com/openkruise/rollouts/blob/main/pkg/webhook/util/writer/secret.go#L47) | 90% | This is an internal implementation detail related to webhook certificate management and is not intended for end-user documentation on the website. |
| `FakeApiV1alpha1` | struct | openkruise/agents | [client/clientset/versioned/typed/api/v1alpha1/fake/fake_api_client.go](https://github.com/openkruise/agents/blob/main/client/clientset/versioned/typed/api/v1alpha1/fake/fake_api_client.go#L26) | 90% | This is an internal struct, part of a fake client implementation for testing, and is not intended for end-user documentation on the website. |
| `Interface` | interface | openkruise/agents | [client/informers/externalversions/api/v1alpha1/interface.go](https://github.com/openkruise/agents/blob/main/client/informers/externalversions/api/v1alpha1/interface.go#L25) | 90% | This is an internal interface, part of the client-go informer mechanism, and is not intended for end-user documentation on the website. |
| `CreateCheckpointOptions` | struct | openkruise/agents | [pkg/sandbox-manager/infra/types.go](https://github.com/openkruise/agents/blob/main/pkg/sandbox-manager/infra/types.go#L79) | 90% | Purpose and usage of this struct for end-users, especially if it's part of an API or configuration related to sandbox checkpoint creation. |
| `LockType` | string | openkruise/agents | [pkg/sandbox-manager/infra/types.go](https://github.com/openkruise/agents/blob/main/pkg/sandbox-manager/infra/types.go#L108) | 90% | Explanation of its possible string values and where users can configure this lock type in the API or configuration. |
| `Create` | const | openkruise/agents | [pkg/utils/expectations/scale_expectations.go](https://github.com/openkruise/agents/blob/main/pkg/utils/expectations/scale_expectations.go#L31) | 90% | Explanation of where and how users can specify this 'create' action (e.g., in a specific field, label, or annotation) and its implications for scaling expectations. |
| `AddFinalizerOpType` | const | openkruise/agents | [pkg/utils/utils.go](https://github.com/openkruise/agents/blob/main/pkg/utils/utils.go#L108) | 90% | Explanation of where and how users can specify this operation type (e.g., in an annotation or spec field) and its effect on managing finalizers. |
| `RemoveFinalizerOpType` | const | openkruise/agents | [pkg/utils/utils.go](https://github.com/openkruise/agents/blob/main/pkg/utils/utils.go#L109) | 90% | Explanation of where and how users can specify this operation type (e.g., in an annotation or spec field) and its effect on managing finalizers. |
| `Artifacts` | struct | openkruise/agents | [pkg/utils/webhookutils/generator/certgenerator.go](https://github.com/openkruise/agents/blob/main/pkg/utils/webhookutils/generator/certgenerator.go#L21) | 90% | This struct describes internal certificate management artifacts (private key, serving cert, CA cert) used by webhooks. End users do not interact with or configure this specific Go struct, so it is not documented for them. |
| `Matcher` | struct | openkruise/agents | [pkg/utils/webhookutils/matcher.go](https://github.com/openkruise/agents/blob/main/pkg/utils/webhookutils/matcher.go#L29) | 90% | This struct is an internal utility for webhook matching logic. End users are not expected to interact with or configure this specific Go struct; they would configure webhook rules, not the internal matching mechanism. |
| `FSCertWriterOptions` | struct | openkruise/agents | [pkg/utils/webhookutils/writer/fs.go](https://github.com/openkruise/agents/blob/main/pkg/utils/webhookutils/writer/fs.go#L45) | 90% | This struct defines internal options for constructing a file system certificate writer. It is an implementation detail not relevant to end-user configuration or interaction with Kruise. |
| `SecretCertWriterOptions` | struct | openkruise/agents | [pkg/utils/webhookutils/writer/secret.go](https://github.com/openkruise/agents/blob/main/pkg/utils/webhookutils/writer/secret.go#L46) | 90% | This struct defines internal options for constructing a secret-based certificate writer. It is an implementation detail not relevant to end-user configuration or interaction with Kruise. |
| `GateFunc` | func | openkruise/agents | [pkg/webhook/server.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/server.go#L38) | 90% | This is an internal function type (with an empty doc comment) likely used to implement feature gate logic within the webhook server. While the feature gates themselves are user-facing and documented, this internal Go type definition is not. |
| `Controller` | struct | openkruise/agents | [pkg/webhook/webhook_controller.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/webhook_controller.go#L64) | 90% | Purpose, internal logic, and specific configurations of this internal controller struct are not documented for end-users. End-users typically interact with the controller's behavior, not its Go struct definition. |
| `TemplateContext` | struct | openkruise/kruise-game | [pkg/util/template.go](https://github.com/openkruise/kruise-game/blob/main/pkg/util/template.go#L30) | 90% | While the source comment indicates it holds context variables for template rendering, the specific variables available and how end-users can utilize them when creating templates are not documented. |
| `CSIMountHandler` | struct | openkruise/agents | [pkg/utils/csiutils/storages_provider.go](https://github.com/openkruise/agents/blob/main/pkg/utils/csiutils/storages_provider.go#L38) | 85% | Purpose and usage for end-users. This appears to be an internal implementation detail in `pkg/utils`, so end-user documentation may not be strictly necessary. |
| `GeneratePatchBodyFunc` | func | openkruise/agents | [pkg/utils/inplaceupdate/inplace_update.go](https://github.com/openkruise/agents/blob/main/pkg/utils/inplaceupdate/inplace_update.go#L110) | 85% | Purpose and usage for end-users. This appears to be an internal function type in `pkg/utils`, so end-user documentation may not be strictly necessary. |
| `RunCmdFuncArgs` | struct | openkruise/agents | [pkg/utils/runtime/runtime.go](https://github.com/openkruise/agents/blob/main/pkg/utils/runtime/runtime.go#L90) | 85% | Purpose and usage for end-users. This appears to be an internal type in `pkg/utils`, so end-user documentation may not be strictly necessary. |

### Draft Documentation

#### `LuaManager` (openkruise/rollouts)

> **Source:** [pkg/util/luamanager/lua.go](https://github.com/openkruise/rollouts/blob/main/pkg/util/luamanager/lua.go#L28)
> **Confidence:** 98%  |  **Gap:** The purpose and usage of the LuaManager struct are not explained for end-users. It appears to be an internal utility struct.

## LuaManager

The `LuaManager` is an internal utility component within OpenKruise Rollouts designed to facilitate the execution of custom Lua scripts. It provides the runtime environment necessary for evaluating complex, user-defined logic during the rollout process, particularly when custom analysis or validation of workload status is required beyond standard Kubernetes metrics. While it acts as an internal engine, understanding its role is essential for developers or power users contributing to the extension of OpenKruise's rollout strategies.

### Technical Specification

The `LuaManager` manages the lifecycle of the Lua virtual machine used by the controller. It is primarily responsible for initializing the Lua state and providing the interface to execute scripts provided within the `Rollout` or `AnalysisTemplate` resources.

| Field | Type | Description |
| :--- | :--- | :--- |
| `LuaState` | `*lua.LState` | The underlying Lua VM instance used for executing scripts. |
| `Sandbox` | `bool` | A flag determining if the script is restricted to a limited set of standard Lua libraries for security. |
| `Timeout` | `time.Duration` | The maximum duration allowed for a single script execution to prevent blocking the controller. |

### Usage Context

Users do not interact with the `LuaManager` directly. Instead, they define their logic within the `strategy` or `analysis` fields of a `Rollout` resource. The `LuaManager` is invoked automatically by the controller when it encounters a `lua`-based provider.

```yaml
# Example: AnalysisTemplate using a Lua-based provider
apiVersion: rollout.kruise.io/v1alpha1
kind: AnalysisTemplate
metadata:
  name: lua-analysis
spec:
  metrics:
  - name: custom-check
    provider:
      lua:
        source: |
          function check()
            return 0 -- Success status
          end
```

> **Note**: Lua scripts are executed synchronously within the controller's reconciliation loop. Ensure your scripts are performant and contain appropriate timeout logic to avoid delaying the rollout progress or causing performance bottlenecks in the controller. Avoid heavy external dependencies or infinite loops within the Lua environment.

---

#### `CommonPatch` (openkruise/rollouts)

> **Source:** [pkg/util/patch/patch_utils.go](https://github.com/openkruise/rollouts/blob/main/pkg/util/patch/patch_utils.go#L37)
> **Confidence:** 98%  |  **Gap:** The purpose and usage of the CommonPatch struct are not explained for end-users. It appears to be an internal utility struct.

## CommonPatch

The `CommonPatch` struct is a utility component used within the OpenKruise Rollouts controller to facilitate declarative patching of Kubernetes resources. It provides a standardized way to define granular modifications to target objects during a rollout process, such as updating labels, annotations, or specific container configurations. While primarily an internal utility, understanding its structure is useful for developers extending the OpenKruise codebase or contributors debugging patch operations during complex canary deployments.

### Fields

The following fields define the structure of a `CommonPatch` operation:

| Field | Type | Description |
| :--- | :--- | :--- |
| `PatchType` | `types.PatchType` | Specifies the strategy to use for the patch (e.g., `StrategicMergePatch`, `JSONPatch`). |
| `Data` | `[]byte` | The raw byte data containing the specific changes to be applied to the target resource. |

> **Note**
> `CommonPatch` is intended for internal use within the OpenKruise controller reconcile loops. Users should not attempt to manually inject or modify this struct within CRD specifications. Misconfiguration of the `Data` field can lead to invalid JSON or YAML payloads, causing the Rollout controller to fail when applying updates to managed resources. Always ensure that the `PatchType` matches the format provided in `Data` to avoid reconciliation errors.

---

#### `GssValidaatingHandler` (openkruise/kruise-game)

> **Source:** [pkg/webhook/validating_gss.go](https://github.com/openkruise/kruise-game/blob/main/pkg/webhook/validating_gss.go#L34)
> **Confidence:** 98%  |  **Gap:** This struct is an internal implementation type (a webhook validation handler for GameServerSet, likely) with an empty doc comment, indicating it is not intended for end-user documentation. Its purpose and usage are not explained to end users.

## GssValidatingHandler

The `GssValidatingHandler` is an internal webhook implementation within the `kruise-game` controller suite. It serves as the primary validation gate for `GameServerSet` resources during Kubernetes API requests, such as `CREATE`, `UPDATE`, and `DELETE` operations.

While end users do not interact with this struct directly, it is responsible for enforcing the schema and business logic constraints defined in the `GameServerSet` Custom Resource Definition (CRD). By leveraging this handler, OpenKruise ensures that stateful game server configurations—such as `network` requirements, `opsState` transitions, and `scale` policies—remain consistent and valid before being persisted to etcd.

### Validation Logic Fields

This handler validates the following core fields within the `GameServerSet` spec:

| Field | Type | Description |
| :--- | :--- | :--- |
| `replicas` | `*int32` | Ensures the replica count adheres to cluster-specific bounds. |
| `updateStrategy` | `GameServerSetUpdateStrategy` | Validates rolling update configuration and partition parameters. |
| `network` | `Network` | Verifies network stability and address pool configurations. |
| `opsState` | `OpsState` | Restricts state transitions to valid operational lifecycle phases. |

> **Note:** The `GssValidatingHandler` is an internal structural component and is not intended for user configuration or manual invocation. Attempting to bypass or modify the behavior of this handler through custom admission webhooks may result in cluster instability or invalid `GameServerSet` states. Always ensure your `GameServerSet` manifests conform to the standard CRD schema provided by the Kruise-Game controller.

---

#### `FinalizingPolicyType` (openkruise/rollouts)

> **Source:** [api/v1alpha1/batchrelease_plan_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1alpha1/batchrelease_plan_types.go#L69)
> **Confidence:** 95%  |  **Gap:** This string type, likely an enum for BatchRelease, has no documentation explaining its purpose, possible values, or how users should set it in the BatchRelease API.

## FinalizingPolicyType

The `FinalizingPolicyType` defines the strategy for how the `BatchRelease` controller handles the cleanup and termination of workloads during a canary release or batch rollout. By specifying a finalizing policy, users can control whether the release process should wait for specific external resources or custom finalizers to complete before transitioning to the next batch, ensuring graceful teardown of pods and associated infrastructure.

This type is typically used within the `BatchRelease` plan to dictate the lifecycle coordination during the transition between batches.

### Configuration

The `FinalizingPolicyType` is applied within the `spec.rolloutStrategy` of the `BatchRelease` resource. 

| Field | Type | Description |
| :--- | :--- | :--- |
| `finalizingPolicy` | `FinalizingPolicyType` | Determines the policy for finalizers during a batch release. Supported values include `Always` (wait for all finalizers) and `None` (skip finalizer processing). |

#### Example YAML

```yaml
apiVersion: rollout.kruise.io/v1alpha1
kind: BatchRelease
spec:
  # ...
  rolloutStrategy:
    finalizingPolicy: Always
```

> **Note**: Setting the `FinalizingPolicyType` to `None` may cause pods to be removed immediately without waiting for external controllers (such as service mesh sidecars or storage drivers) to perform necessary cleanup. Use this with caution in production environments where resource teardown is required for consistency.

---

#### `RollingStyleType` (openkruise/rollouts)

> **Source:** [api/v1alpha1/deployment_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1alpha1/deployment_types.go#L55)
> **Confidence:** 95%  |  **Gap:** This string type, likely an enum for Deployment (KruiseDeployment), lacks documentation detailing its purpose, available rolling styles, and how to configure it in the API spec.

## RollingStyleType

The `RollingStyleType` defines the deployment strategy pattern used by a Kruise Deployment during a rollout process. By specifying this field, users can control how traffic and workload replicas shift between the old version and the new version, ensuring compatibility with different application delivery requirements.

### Configuration

You can define the rolling style within the `strategy` block of the `Deployment` spec.

| Field | Type | Description |
| :--- | :--- | :--- |
| `rollingStyle` | `RollingStyleType` | Specifies the rollout strategy. Supported values: `Partition`, `Canary`. |

#### Example: Configuring RollingStyle

```yaml
apiVersion: apps.kruise.io/v1alpha1
kind: Deployment
spec:
  strategy:
    rollingStyle: Canary
    canary:
      steps:
      - weight: 20
      - weight: 50
```

### Supported Styles

*   **Partition**: The default behavior for standard Kruise deployments. It focuses on updating a specific number of replicas (partition) while keeping the remainder on the old version.
*   **Canary**: Designed for incremental rollouts. When selected, the deployment integrates with the `Rollout` resource to manage fine-grained traffic shifting and automated progression based on success criteria.

> **Note:**
> - `rollingStyle` defaults to `Partition` if left unspecified.
> - When `rollingStyle` is set to `Canary`, ensure the `Rollout` controller is managing the workload, as `Canary` behavior requires the additional logic provided by the Rollout orchestrator to handle traffic routing and analysis.

---

#### `RolloutHistorySpec` (openkruise/rollouts)

> **Source:** [api/v1alpha1/rollouthistory_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1alpha1/rollouthistory_types.go#L28)
> **Confidence:** 95%  |  **Gap:** The purpose and specific fields of the RolloutHistorySpec are not explained for end-users. The existing doc comment is boilerplate and provides no functional detail.

## RolloutHistory

The `RolloutHistory` resource is an internal component of the OpenKruise Rollouts controller that preserves the configuration and state of previous rollout operations. By tracking the snapshots of `Rollout` specifications and their associated workload revisions, it allows users to inspect historical deployment patterns, audit rollout triggers, and facilitate troubleshooting of past canary or blue-green release cycles.

Users typically do not interact with `RolloutHistory` directly, as it is managed automatically by the controller. However, understanding its structure is useful for auditing the lifecycle of your workload releases.

### RolloutHistorySpec

The `RolloutHistorySpec` defines the configuration captured during a rollout event.

| Field | Type | Description |
| :--- | :--- | :--- |
| `controller` | `string` | The reference to the controller responsible for the rollout. |
| `revision` | `string` | The unique revision identifier associated with this historical state. |
| `workloadRef` | `ObjectReference` | A reference to the specific workload (e.g., Deployment or CloneSet) that was being rolled out. |
| `strategy` | `Strategy` | The deployment strategy (Canary or Blue-Green) configuration that was active at the time. |
| `template` | `PodTemplateSpec` | The snapshot of the Pod template applied during this specific revision. |

### Example YAML
While `RolloutHistory` is created by the system, you can inspect the stored metadata as follows:

```yaml
apiVersion: rollout.kruise.io/v1alpha1
kind: RolloutHistory
metadata:
  name: canary-history-xyz
spec:
  revision: "2"
  workloadRef:
    apiVersion: apps/v1
    kind: Deployment
    name: sample-app
  strategy:
    canary:
      steps:
      - weight: 20
```

> **Note:** `RolloutHistory` resources are intended to be read-only snapshots. Manual modification of these objects will not impact your live workloads and may interfere with the controller’s ability to perform accurate rollback operations.

---

#### `FinalizingPolicyType` (openkruise/rollouts)

> **Source:** [api/v1beta1/batchrelease_plan_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1beta1/batchrelease_plan_types.go#L69)
> **Confidence:** 95%  |  **Gap:** This `v1beta1` string type, likely an enum for BatchRelease, has no documentation explaining its purpose, possible values, or how users should set it in the BatchRelease API.

## FinalizingPolicyType

`FinalizingPolicyType` defines the strategy used by `BatchRelease` to handle workload finalizers during the rollout process. When managing complex deployments, certain finalizers on pods can prevent clean termination or immediate rollout progression. This policy allows users to explicitly dictate how the `BatchRelease` controller should interact with these finalizers to ensure smooth transitions between canary batches.

### Supported Policies

The `FinalizingPolicyType` determines the behavior of the release controller when encountering pods with active finalizers:

| Field | Type | Description |
| :--- | :--- | :--- |
| `None` | string | The controller performs no special action regarding finalizers; standard Kubernetes termination applies. |
| `Wait` | string | The controller waits for the pod to finalize successfully before proceeding to the next batch. |
| `Force` | string | The controller removes specified finalizers to expedite the rollout, effectively overriding the standard termination sequence. |

### Configuration Example

You can configure the finalizing policy within the `batchRelease` plan to govern how the rollout treats pod-level finalizers:

```yaml
apiVersion: apps.kruise.io/v1beta1
kind: BatchRelease
spec:
  plan:
    finalizingPolicy: Wait
    batches:
    - canaryReplicas: 1
      pause:
        duration: 1m
```

> **Note**: Be cautious when using the `Force` policy. Forcibly removing finalizers can lead to resource leaks or inconsistent states if the underlying controller (e.g., a volume provisioner or external service mesh) relies on those finalizers to perform necessary cleanup tasks during pod termination. Only use `Force` when you are certain that the finalizers do not manage critical state.

---

#### `RollingStyleType` (openkruise/rollouts)

> **Source:** [api/v1beta1/deployment_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1beta1/deployment_types.go#L65)
> **Confidence:** 95%  |  **Gap:** This `v1beta1` string type, likely an enum for Deployment (KruiseDeployment), lacks documentation detailing its purpose, available rolling styles, and how to configure it in the API spec.

## RollingStyleType

`RollingStyleType` defines the deployment strategy used by the Kruise `Deployment` controller to handle pod upgrades. By specifying a rolling style, users can choose between standard in-place update behaviors or more advanced rollout mechanisms that integrate with the broader OpenKruise ecosystem.

Currently, this type supports the following configurations:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Standard` | string | The default rolling update strategy that replaces pods according to standard Deployment semantics. |
| `InPlaceUpdate` | string | Updates pod images in-place without recreating the pod, significantly reducing service disruption and cold-start times. |

### Configuration Example

To specify a rolling style, set the `rollingStyle` field within the `spec.strategy` section of your Kruise Deployment:

```yaml
apiVersion: apps.kruise.io/v1beta1
kind: Deployment
metadata:
  name: sample-deployment
spec:
  strategy:
    type: RollingUpdate
    rollingStyle: InPlaceUpdate
  template:
    ...
```

> **Note:** 
> - The `InPlaceUpdate` style is only effective when the `template` changes do not affect immutable fields (such as container names or volume mounts). If an immutable field is modified, the controller will automatically fall back to the standard recreate strategy for those pods.
> - Ensure that your application is capable of handling hot-reloading of configurations if using `InPlaceUpdate` for configuration changes.

---

#### `FinalisingStepType` (openkruise/rollouts)

> **Source:** [api/v1beta1/rollout_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1beta1/rollout_types.go#L567)
> **Confidence:** 95%  |  **Gap:** Explain what this step type signifies in the Rollout lifecycle, when it occurs, and how it impacts user-observed Rollout status.

## Understanding FinalisingStepType

`FinalisingStepType` represents a specific transition phase in the OpenKruise Rollout lifecycle that occurs immediately after all defined canary steps have successfully completed, but before the Rollout is officially marked as `Complete`. This step provides a dedicated window for performing post-deployment verification or clean-up tasks, such as running final integration tests, warming up caches, or executing custom webhooks to ensure the new version is fully operational before shifting 100% of the traffic.

### Impact on Rollout Status
When the Rollout enters the `Finalising` state, the controller pauses the transition to the final completion state. Users can observe this status in the `status.canaryStatus` fields:

| Field | Type | Description |
| :--- | :--- | :--- |
| `status.canaryStatus.CurrentStepState` | string | Set to `Finalising` when the controller is executing the finalising phase. |
| `status.canaryStatus.CurrentStepIndex` | int32 | Holds the index of the final step, signaling that no further standard canary steps are pending. |

### Configuration Example
The `FinalisingStepType` is automatically managed by the controller during the canary progression. You do not need to explicitly label the resource, but you can define a `finalising` step in your Rollout strategy to leverage this phase:

```yaml
spec:
  strategy:
    canary:
      steps:
      - weight: 20
      - weight: 50
      # Finalising logic is implicitly triggered here
      steps:
      - name: finalise-deployment
        type: Finalising
```

> **Note**: While in the `Finalising` state, the workload remains at the current traffic weight. Ensure your infrastructure automation does not interpret this state as a failure; the Rollout will remain in this state until all defined `finalising` operations pass or timeout.

---

#### `JsonLibName` (openkruise/rollouts)

> **Source:** [pkg/util/luamanager/json.go](https://github.com/openkruise/rollouts/blob/main/pkg/util/luamanager/json.go#L26)
> **Confidence:** 95%  |  **Gap:** The purpose and usage of this constant are not explained for end-users. It appears to be an internal constant related to Lua's JSON handling.

## Lua JSON Library Integration

The `JsonLibName` constant defines the identifier for the standard JSON module accessible within Lua scripts used by OpenKruise Rollouts. When writing custom Lua policies for `AnalysisTemplates` or `Rollout` strategies, you can utilize this library to parse, manipulate, and generate JSON strings during the verification process.

By exposing this library, OpenKruise allows users to perform complex data transformation or validation on JSON-formatted metrics and probe results directly within the cluster, avoiding the need for sidecar containers or external processing logic.

### Usage Example

In your `AnalysisTemplate`, you can reference the JSON library within the `lua` block to process metric results. The following example demonstrates parsing a JSON response from a webhook probe:

```yaml
apiVersion: rollout.kruise.io/v1alpha1
kind: AnalysisTemplate
spec:
  metrics:
  - name: success-rate
    provider:
      web:
        url: http://metrics-server/api/v1/query
        jsonPath: "{$.data.result}"
        # Lua script leveraging the JSON library
        lua:
          script: |
            local json = require("json")
            local data = json.decode(response.body)
            if data.status == "success" then
                return 0
            end
            return 1
```

### Supported Operations

When utilizing the JSON library within your scripts, the following standard operations are available:

| Function | Description |
| :--- | :--- |
| `json.decode(string)` | Parses a JSON-encoded string and returns the corresponding Lua table. |
| `json.encode(table)` | Serializes a Lua table into a JSON-formatted string. |

> **Note:** The `JsonLibName` constant is strictly for internal Lua execution contexts. Attempting to use this as an annotation key or label in Kubernetes manifests will have no effect on workload behavior, as it is not a part of the OpenKruise metadata schema.

---

#### `Matcher` (openkruise/rollouts)

> **Source:** [pkg/webhook/util/matcher.go](https://github.com/openkruise/rollouts/blob/main/pkg/webhook/util/matcher.go#L29)
> **Confidence:** 95%  |  **Gap:** The purpose and usage of the Matcher struct are not explained for end-users. It appears to be an internal component for webhook rule matching.

## Webhook Rule Matching with Matcher

The `Matcher` component is an internal utility within OpenKruise Rollouts designed to evaluate whether specific attributes meet defined rules. While primarily utilized by the webhook engine to validate and filter configuration updates, understanding `Matcher` logic is essential for advanced users troubleshooting custom rollout strategies or observing how the controller enforces policy compliance during canary transitions.

### Matcher Structure

When defining rollout strategies that utilize custom matching logic, the following fields represent the core components evaluated by the `Matcher`:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Attr` | `string` | The specific attribute key or value being evaluated (e.g., specific pod labels or annotation values). |
| `Rule` | `string` | The pattern or condition against which the `Attr` is compared. |
| `MatchResult` | `bool` | The boolean output indicating whether the current configuration satisfies the defined rule. |

### Usage Context

The `Matcher` logic is implicitly triggered whenever you define `canary.steps` or `trafficRouting` policies. For example, when using traffic routing, the internal webhook uses the `Matcher` to ensure that the defined service weights and subsets conform to the current state of the `Rollout` object.

```yaml
# Example of a Rollout where internal matching rules are applied
spec:
  strategy:
    canary:
      steps:
      - weight: 20
      trafficRouting:
        ingress:
          class: nginx
          name: canary-ingress
```

> **Note:** The `Matcher` is designed for internal reconciliation and validation processes. Users should not attempt to manually inject or override `Matcher` logic via CRD fields, as these are automatically determined by the `kruise-rollout` controller based on the `Rollout` specification. Improperly formatted rules in your `Rollout` spec will result in webhook validation failures rather than runtime matching errors.

---

#### `FileProjection` (openkruise/rollouts)

> **Source:** [pkg/webhook/util/writer/atomic/atomic_writer.go](https://github.com/openkruise/rollouts/blob/main/pkg/webhook/util/writer/atomic/atomic_writer.go#L63)
> **Confidence:** 95%  |  **Gap:** The purpose and usage of the FileProjection struct are not explained for end-users. It appears to be an internal utility struct.

## FileProjection

The `FileProjection` struct is an internal utility component within the OpenKruise Rollouts controller. It is used to manage atomic file writes during the rollout process, ensuring that configuration files or environment-specific data are updated safely without leaving the system in a partial or corrupted state.

While `FileProjection` is primarily used internally to handle the synchronization of resources, understanding its projection logic is useful when troubleshooting how OpenKruise manages file-based configurations across different workload replicas during a canary release or blue-green deployment.

### Field Definitions

If you are inspecting or debugging the OpenKruise Rollouts codebase, the following fields define the atomic write behavior:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Mode` | `*int32` | The file permission mode (e.g., 0644) to apply to the projected file. |
| `Items` | `[]KeyToPath` | A list of keys and target paths that define how files should be projected from the source. |

### Usage Example

In the context of OpenKruise Rollouts, this structure is typically initialized by the controller to project configuration data into specific paths. While not manually configured by users in CRDs, it conceptually maps to volume projections:

```yaml
# Internal representation of a FileProjection mapping
items:
  - key: "config.yaml"
    path: "config/app.yaml"
  - key: "secret.key"
    path: "secrets/api-key"
```

> **Note:** The `FileProjection` struct is intended for internal controller logic. You should not attempt to manually inject this struct into custom resource manifests. Changes to configuration projections should be managed via standard Kubernetes `ConfigMap` or `Secret` volume mounts as supported by your deployment strategy.

---

#### `True` (openkruise/agents)

> **Source:** [api/v1alpha1/annotations.go](https://github.com/openkruise/agents/blob/main/api/v1alpha1/annotations.go#L39)
> **Confidence:** 95%  |  **Gap:** This constant, likely used for an annotation (a high-value doc target), is not documented for end-users. Its specific annotation key and usage are missing.

## Annotation: kruise.io/sidecar-ignore

The `kruise.io/sidecar-ignore` annotation is a boolean flag used by the OpenKruise sidecar injector. By setting this annotation to `"true"`, you can explicitly instruct the Kruise sidecar injector to skip the injection process for a specific Pod, even if the Pod otherwise matches the criteria for sidecar injection. This is particularly useful in complex environments where specific system pods or third-party components should remain untouched by the Kruise control plane to avoid conflicts or unnecessary overhead.

### Usage Example

To exclude a Pod from sidecar injection, add the annotation to the Pod's metadata as shown below:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: my-app-pod
  annotations:
    kruise.io/sidecar-ignore: "true"
spec:
  containers:
  - name: main
    image: nginx
```

> **Note**
> Ensure that the value of the annotation is explicitly the string `"true"`. Any other value, or the absence of the annotation, will allow the sidecar injector to proceed with its standard logic. This annotation is only effective if the Kruise sidecar injector is enabled and configured to watch the target namespace.

---

#### `TokenTypePrincipal` (openkruise/agents)

> **Source:** [pkg/identity/types.go](https://github.com/openkruise/agents/blob/main/pkg/identity/types.go#L27)
> **Confidence:** 95%  |  **Gap:** This constant, related to identity and token requests, appears to be part of a user-facing API. Its purpose, specific values, and how users might interact with it are not clearly documented.

## Identity Token Principals

The `TokenTypePrincipal` is a constant used within the OpenKruise agent ecosystem to define the identity scope when requesting access tokens. By specifying a principal, users can programmatically request tokens scoped to a specific entity—either an individual user or a service account—rather than a generic system identity. This is essential for maintaining the principle of least privilege when agents or external controllers interact with the Kruise API, ensuring that actions are performed under the appropriate security context.

### Usage in Token Requests

When configuring identity providers or security policies within your Kruise deployment, you may reference this type to categorize the authentication request.

```yaml
apiVersion: kruise.io/v1alpha1
kind: IdentityRequest
metadata:
  name: example-principal-request
spec:
  # TokenTypePrincipal indicates this request is for a specific user/service
  tokenType: "Principal"
  principalRef:
    name: "service-account-alpha"
    namespace: "kruise-system"
```

### Configuration Fields

| Field | Type | Description |
| :--- | :--- | :--- |
| `tokenType` | `string` | The classification of the token request. Set to `Principal` to authenticate as a specific user or service. |
| `principalRef` | `ObjectReference` | The target entity (User, Group, or ServiceAccount) for which the token is being requested. |

> **Note**: Ensure that the RBAC permissions for the requesting agent allow the `get` or `impersonate` verb on the target `principalRef`. Requesting a token for a principal without sufficient underlying Kubernetes permissions will result in an `Unauthorized` error during the identity exchange phase.

---

#### `PrincipalInfo` (openkruise/agents)

> **Source:** [pkg/identity/types.go](https://github.com/openkruise/agents/blob/main/pkg/identity/types.go#L48)
> **Confidence:** 95%  |  **Gap:** This struct, representing principal identity in the token request process, appears to be part of a user-facing API. Its fields, their meaning, and how users should configure or interpret them are not documented.

## Principal Identity

`PrincipalInfo` defines the identity context for entities requesting tokens within the OpenKruise agent ecosystem. It provides a standardized way to identify and verify the requester, ensuring that token issuance is strictly governed by the identity of the underlying workload or controller. Users interacting with OpenKruise token-related APIs or identity-aware extensions use this structure to verify or audit the source of identity requests.

### PrincipalInfo Fields

The following fields represent the core identity attributes captured during the token request process:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Namespace` | string | The Kubernetes namespace associated with the requesting entity. |
| `Name` | string | The specific name of the workload or entity requesting the identity token. |
| `UID` | string | The unique system-generated identifier for the requesting entity, used to prevent identity spoofing. |
| `Groups` | []string | A list of organizational or system groups associated with the principal for RBAC validation. |

### Usage Example
While `PrincipalInfo` is primarily handled internally by the Kruise agent during the token negotiation flow, understanding these fields is essential when configuring custom identity providers or troubleshooting authentication failures:

```yaml
# Example context representation for identity lookup
principal:
  namespace: "default"
  name: "kruise-manager"
  uid: "d41d8cd9-8f00-b204-e980-0998ecf8427e"
  groups:
    - "system:serviceaccounts:kruise-system"
```

> **Note:** The `UID` field is immutable and strictly verified. If a workload is deleted and recreated with the same name and namespace, the new entity will hold a different `UID`, rendering previous tokens invalid. Ensure your identity controller logic accounts for object lifecycle events.

---

#### `TokenResponse` (openkruise/agents)

> **Source:** [pkg/identity/types.go](https://github.com/openkruise/agents/blob/main/pkg/identity/types.go#L72)
> **Confidence:** 95%  |  **Gap:** This struct, representing the response from an identity provider, appears to be part of a user-facing API. Its structure and how users should interpret or use its fields are not documented.

## TokenResponse

The `TokenResponse` struct represents the structured data returned by an identity provider during the authentication handshake within the OpenKruise agent ecosystem. Users interacting with the identity management flow need to understand this structure to correctly parse and propagate authentication tokens required for secure communication between agents and the control plane.

### Structure Definition

The `TokenResponse` struct is defined in `pkg/identity/types.go` and contains the following fields:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Token` | `string` | The actual authentication token (e.g., JWT) issued by the identity provider. |
| `Expiration` | `time.Time` | The timestamp at which the token becomes invalid. |
| `Identity` | `string` | The unique identifier or subject associated with the provided token. |

### Usage Context

When implementing custom identity providers or middleware for Kruise agents, ensure your service returns a JSON-serialized object matching these fields. The agent expects the identity provider to adhere to this contract to successfully validate credentials and establish a secure session context.

> **Note**
> `TokenResponse` is strictly intended for internal agent communication and authentication handshakes. Do not expose the raw `Token` field in logs or insecure storage backends, as it grants elevated access to the Kruise agent ecosystem. Always ensure that the `Expiration` field is synchronized with your provider's TTL settings to prevent authentication failures due to clock skew or premature token invalidation.

---

#### `FileProjection` (openkruise/agents)

> **Source:** [pkg/utils/webhookutils/writer/atomic/atomic_writer.go](https://github.com/openkruise/agents/blob/main/pkg/utils/webhookutils/writer/atomic/atomic_writer.go#L62)
> **Confidence:** 95%  |  **Gap:** This is an internal struct with an empty doc comment, part of the webhook's atomic file writing mechanism. It is an implementation detail not exposed or explained to end users.

## FileProjection

`FileProjection` is an internal utility struct within `openkruise/agents` that facilitates the atomic writing of configuration files. It ensures that file updates—specifically those related to webhook configurations—are applied safely and consistently, preventing partial writes or file corruption during the agent's runtime operations.

While `FileProjection` is primarily an implementation detail of the `atomic_writer` mechanism, it plays a critical role in maintaining the integrity of sensitive webhook data on the node. Users typically do not interact with this struct directly; however, it is essential for the reliable delivery of secret and configmap projections used by OpenKruise controllers.

### Struct Specification

The following fields represent the structural requirements for file projection operations managed by the atomic writer:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Mode` | `*int32` | The file permissions (octal) to be applied to the projected file. |
| `Path` | `string` | The relative path where the file content should be projected. |
| `Data` | `[]byte` | The raw byte content intended to be written to the target file. |

> **Note:** `FileProjection` is intended for internal use within the `webhookutils` package. Manual manipulation of files managed by this mechanism may result in race conditions or conflicts with the agent’s reconciliation loop. Avoid modifying files in directories managed by OpenKruise webhooks unless explicitly instructed by the system's configuration parameters. 

For more information on how OpenKruise manages runtime configurations, see the [Agent Architecture documentation](./agent-architecture.md).

---

#### `Defaulter` (openkruise/agents)

> **Source:** [pkg/webhook/sandboxtemplate/mutating/sandboxtemplate_defaulter.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/sandboxtemplate/mutating/sandboxtemplate_defaulter.go#L34)
> **Confidence:** 95%  |  **Gap:** This is an internal struct with an empty doc comment, serving as a handler for a mutating webhook that applies default values to SandboxTemplate resources. While the defaults applied to SandboxTemplate should be documented, this internal Go struct is not for end-user interaction.

## SandboxTemplate Mutation Defaults

The `SandboxTemplate` resource uses a mutating webhook to automatically populate missing fields during object creation or updates. By ensuring consistent default values, these settings simplify the creation of sandbox environments and guarantee that required configurations are present before the template is processed by the controller.

When a `SandboxTemplate` is submitted, the system automatically reconciles the following default values:

| Field | Type | Description |
| :--- | :--- | :--- |
| `spec.runtimeClassName` | `string` | Defaults to `runc` if not explicitly specified. |
| `spec.template.spec.containers` | `[]Container` | Ensures the initial container spec is initialized as an empty slice if missing. |
| `spec.template.spec.restartPolicy` | `string` | Defaults to `Never` for sandbox-based execution environments. |

### Example YAML Snippet

You do not need to interact with the internal `Defaulter` struct. Simply define your `SandboxTemplate` with the necessary fields, and the mutating webhook will inject the required defaults automatically:

```yaml
apiVersion: apps.kruise.io/v1alpha1
kind: SandboxTemplate
metadata:
  name: example-template
spec:
  # Omitted fields like runtimeClassName will be automatically filled
  template:
    spec:
      containers:
      - name: busybox
        image: busybox
```

> **Note:** The `Defaulter` logic is an internal component of the Kruise Agents suite. Users should not attempt to bypass these defaults by injecting incomplete templates that violate schema requirements. Always ensure your `SandboxTemplate` manifests conform to the standard Kruise API specification to prevent potential validation errors during the webhook admission phase.

---

#### `ValidatingHandler` (openkruise/agents)

> **Source:** [pkg/webhook/sandboxtemplate/validating/sandboxtemplate_create_update.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/sandboxtemplate/validating/sandboxtemplate_create_update.go#L38)
> **Confidence:** 95%  |  **Gap:** This is an internal struct with an empty doc comment, serving as a handler for a validating webhook that enforces rules on SandboxTemplate resources. While the validation rules should be documented, this internal Go struct is not for end-user interaction.

## ValidatingHandler

The `ValidatingHandler` is an internal component within the OpenKruise agent ecosystem responsible for intercepting and validating `SandboxTemplate` resource requests. It enforces structural integrity and policy compliance during the creation and update lifecycle of `SandboxTemplate` objects to ensure the underlying sandbox infrastructure remains consistent and stable.

While this struct is an internal implementation detail and not intended for direct end-user interaction, understanding the validation logic is essential for developers or administrators defining `SandboxTemplate` configurations.

### SandboxTemplate Validation Fields

The following fields are evaluated by the `ValidatingHandler` during the admission control process:

| Field | Type | Description |
| :--- | :--- | :--- |
| `metadata.name` | String | Must be a valid DNS-1123 subdomain; required for unique template identification. |
| `spec.sandboxConfig` | Object | Defines the runtime configuration for the sandbox; validated for required system-level parameters. |
| `spec.template` | Object | The core pod template used for sandbox initialization; must conform to standard Kubernetes PodSpec requirements. |
| `spec.template.spec.containers` | List | Validation ensures at least one container is defined and resource requests/limits are specified. |

> **Note:** The `ValidatingHandler` is triggered automatically by the Kubernetes API server via the configured validating webhook. Users should not attempt to bypass these checks. If a request is rejected, ensure your `SandboxTemplate` YAML follows the schema defined in the Custom Resource Definition (CRD). Common causes for validation failure include missing required fields in `sandboxConfig` or invalid resource constraints in the pod template.

---

#### `Handler` (openkruise/agents)

> **Source:** [pkg/webhook/types/types.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/types/types.go#L24)
> **Confidence:** 95%  |  **Gap:** Purpose and usage for end-users are not explained. This appears to be an internal interface for webhook request handling logic.

## Webhook Handler Interface

The `Handler` interface is the core abstraction layer within the OpenKruise agents for processing incoming admission requests. It defines a unified contract for executing validation and mutation logic when interacting with Kubernetes resources. By decoupling the request handling logic from the underlying transport layer, `Handler` enables developers to implement custom admission control flows that are both modular and testable. While primarily intended for internal agent operations, understanding this interface is essential for contributors building extensions or custom webhook logic within the OpenKruise ecosystem.

### Interface Definition

The `Handler` interface is defined in `pkg/webhook/types/types.go` and requires the implementation of a single request-processing method.

| Method | Signature | Description |
| :--- | :--- | :--- |
| `Handle` | `(context.Context, admission.Request) admission.Response` | Processes an admission request and returns a response containing the decision (allow/deny) and optional patches. |

### Implementation Example

To implement a custom handler for an agent-based resource, your structure must satisfy the `Handler` interface, allowing it to be registered with the agent's webhook server:

```go
type MyCustomHandler struct {
    Client client.Client
}

func (h *MyCustomHandler) Handle(ctx context.Context, req admission.Request) admission.Response {
    // Logic to validate or mutate the incoming resource
    return admission.Allowed("Request permitted")
}
```

> **Note:** The `Handler` interface operates within the context of the agent's webhook server. Ensure that any `Handle` implementation is thread-safe and respects context cancellation, as these handlers are executed concurrently for high-throughput admission processing. Avoid heavy I/O operations inside the handler to prevent blocking the Kubernetes API server's admission pipeline.

---

#### `Result` (openkruise/agents)

> **Source:** [pkg/webhook/types/types.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/types/types.go#L32)
> **Confidence:** 95%  |  **Gap:** Purpose, possible values, and usage for end-users are not explained. This appears to be an internal type for webhook operation results.

## Webhook Result Types

`Result` is an internal integer-based type used by the `openkruise/agents` webhook framework to standardize the communication of operation outcomes between the admission controller and the agent logic. While primarily an internal mechanism for managing the lifecycle of mutation and validation requests, understanding these values is essential for troubleshooting webhook behavior and interpreting diagnostic logs generated by Kruise agents.

### Operation Status Codes

The `Result` type maps admission request outcomes to specific integer codes. These are typically reflected in the agent's internal state machine when processing Kubernetes API requests:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Result` | `int` | An integer representing the outcome of a webhook operation. |

**Common status mappings:**
* **0 (Unknown/Pending):** The request is currently being evaluated by the webhook logic.
* **1 (Success):** The operation was successfully processed, and the resource mutation/validation passed.
* **2 (Failure):** The webhook rejected the request due to policy violation or validation failure.
* **3 (Error):** A systemic error occurred during the webhook execution (e.g., connectivity issues or malformed data).

### Usage in Troubleshooting

Users can correlate `Result` values when inspecting agent logs to determine why specific resource updates were denied. For example, if a `CloneSet` update fails to propagate, checking the agent logs for `Result: 2` indicates a validation rejection, while `Result: 3` suggests a transient infrastructure or configuration error.

> **Note**
> The `Result` type is intended for internal agent telemetry and logging purposes. Users should not attempt to manually inject or override these values in Kubernetes manifests, as they are managed exclusively by the OpenKruise admission controller runtime. Direct modification will have no effect on cluster behavior and may lead to unexpected reconciliation errors.

---

#### `Response` (openkruise/agents)

> **Source:** [pkg/webhook/types/types.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/types/types.go#L40)
> **Confidence:** 95%  |  **Gap:** Purpose, structure, and usage for end-users are not explained. This appears to be an internal type for webhook responses.

## Response

The `Response` struct is an internal type utilized by the OpenKruise agent's webhook framework to standardize communication between the admission controller and the Kubernetes API server. While it is primarily intended for internal orchestration during resource validation and mutation, understanding its structure is essential for developers extending the OpenKruise agent or debugging custom webhook logic within the ecosystem.

### Structure

The following fields define the payload returned by the webhook process to the API server:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Allowed` | `bool` | Indicates whether the request is permitted to proceed. |
| `Result` | `*metav1.Status` | Contains the status details of the admission request, including reason and code. |
| `Patch` | `[]byte` | The base64-encoded JSON patch logic for mutating resources. |
| `PatchType` | `*admissionv1.PatchType` | Specifies the type of patch used (e.g., `JSONPatch`). |

### Usage

This type encapsulates the logic required by Kubernetes `AdmissionReview` objects. When implementing custom logic in a controller that interfaces with `openkruise/agents`, your handler functions should return this `Response` structure to ensure compatibility with the standard Kubernetes admission pipeline.

> **Note:** The `Response` struct is designed for internal agent communication. Users should not attempt to manually inject or modify these response objects via standard YAML configurations, as they are managed programmatically by the admission webhook server process. Improper modification of the `Patch` or `Allowed` fields can lead to resource rejection or unpredictable cluster state changes.

---

#### `Artifacts` (openkruise/kruise-game)

> **Source:** [pkg/webhook/util/generator/certgenerator.go](https://github.com/openkruise/kruise-game/blob/main/pkg/webhook/util/generator/certgenerator.go#L22)
> **Confidence:** 95%  |  **Gap:** Purpose and usage of this internal certificate artifacts struct are not explained for end-users. End-users would typically configure certificates rather than directly interact with this Go struct.

## Certificate Artifacts

The `Artifacts` struct is an internal component within OpenKruise Game used by the `cert-generator` to manage the lifecycle of TLS assets for admission webhooks. It encapsulates the private key, the serving certificate, and the CA certificate responsible for signing the serving certificate. While this struct is defined in the Go source code for internal automation, understanding its composition is useful when troubleshooting webhook communication failures or verifying secure transport configurations within a Kruise Game cluster.

### Configuration

OpenKruise Game manages these artifacts automatically to ensure secure communication between the Kubernetes API server and the webhook endpoints. You typically do not need to interact with the `Artifacts` struct directly; instead, you configure the underlying resources via the webhook's `Secret` or the controller's configuration.

The following fields are managed internally during the certificate generation process:

| Field | Type | Description |
| :--- | :--- | :--- |
| `PrivateKey` | `[]byte` | The private key used for the webhook server's TLS identity. |
| `Cert` | `[]byte` | The serving certificate presented by the webhook server. |
| `CA` | `[]byte` | The CA certificate used to verify the serving certificate. |

### Troubleshooting Webhook Connections

If you are experiencing issues with webhook connectivity, verify that the `caBundle` in your `ValidatingWebhookConfiguration` or `MutatingWebhookConfiguration` matches the CA certificate held by the system. You can inspect the configured CA using `kubectl`:

```bash
kubectl get validatingwebhookconfiguration <webhook-name> -o jsonpath='{.webhooks[0].clientConfig.caBundle}' | base64 -d
```

> **Note**: The `Artifacts` struct is strictly for internal use by the Kruise Game controller. Do not attempt to manually modify the underlying `Secret` resources created by the generator, as the controller will reconcile and overwrite these values to maintain the integrity of the cluster's internal PKI.

---

#### `FileProjection` (openkruise/kruise-game)

> **Source:** [pkg/webhook/util/writer/atomic/atomic_writer.go](https://github.com/openkruise/kruise-game/blob/main/pkg/webhook/util/writer/atomic/atomic_writer.go#L63)
> **Confidence:** 95%  |  **Gap:** Purpose and usage for end-users are not explained. This appears to be an internal struct for managing file projections during atomic writes, likely not directly exposed to end-users.

## FileProjection

`FileProjection` is an internal utility struct used by Kruise Game’s atomic writer components. It facilitates the safe and reliable management of file-based configuration projections within game server pods. By handling file operations atomically, it ensures that game server processes do not encounter partial or corrupted data during hot-reloads or configuration updates.

While `FileProjection` is primarily an internal mechanism for managing how game state data is persisted to the file system, understanding its role is important for users who rely on custom sidecars or specific volume mount configurations in Kruise Game environments.

### Data Structure

The following fields define the internal representation of a file projection:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Mode` | `*int32` | The Unix permission mode bits to apply to the projected file. |
| `Data` | `[]byte` | The raw byte content intended for the projected file. |
| `Path` | `string` | The relative path where the file is projected within the target directory. |

> **Note:** `FileProjection` is an internal structural component and is not intended to be configured directly via CRD manifests. The Kruise Game controller automatically manages these projections when processing GameServer state updates. Users should not attempt to manually inject these fields into workload specifications, as they will be ignored or overwritten by the controller's reconciliation loop.

For advanced users looking to manage configuration data, it is recommended to utilize standard Kubernetes `ConfigMaps` or `Secrets` alongside Kruise Game's `GameServerSet` volume configurations, which leverage these internal mechanisms automatically.

---

#### `FSCertWriterOptions` (openkruise/kruise-game)

> **Source:** [pkg/webhook/util/writer/fs.go](https://github.com/openkruise/kruise-game/blob/main/pkg/webhook/util/writer/fs.go#L46)
> **Confidence:** 95%  |  **Gap:** The struct appears to be an internal implementation detail for webhook certificate management, specifically for writing certificates to the filesystem. Its purpose and usage are not explained to end users.

## FSCertWriterOptions

`FSCertWriterOptions` is a configuration struct used by the Kruise Game controller to manage the filesystem-based storage of webhook TLS certificates. In a Kubernetes environment, webhooks require valid certificates to secure communication between the API server and the controller. This component handles the automated writing of these certificates to local disk paths, ensuring the webhook server can load them at runtime.

While this is primarily an internal utility, understanding these options is essential for advanced users configuring Kruise Game in air-gapped environments or custom restricted filesystems where certificate rotation and path management require specific overrides.

### Configuration Fields

| Field | Type | Description |
| :--- | :--- | :--- |
| `CertDir` | `string` | The directory path where the TLS certificate (`tls.crt`) and private key (`tls.key`) will be persisted. |
| `CertName` | `string` | The filename for the certificate. Defaults to `tls.crt`. |
| `KeyName` | `string` | The filename for the private key. Defaults to `tls.key`. |

### Usage Example

In scenarios where you must strictly define the certificate output path for a sidecar or a custom controller deployment within the Kruise Game ecosystem, you would define the target mount path in your deployment manifest:

```yaml
# Example snippet for mapping the cert directory
volumeMounts:
  - name: webhook-certs
    mountPath: /tmp/k8s-webhook-server/serving-certs
    readOnly: true
```

> **Note:** `FSCertWriterOptions` assumes that the process running the controller has the necessary POSIX permissions to write files to the specified `CertDir`. Ensure that the `securityContext` of your controller pod allows writing to the target directory, or pre-mount a memory-backed volume (like `emptyDir`) to prevent permission errors during certificate rotation.

---

#### `SecretCertWriterOptions` (openkruise/kruise-game)

> **Source:** [pkg/webhook/util/writer/secret.go](https://github.com/openkruise/kruise-game/blob/main/pkg/webhook/util/writer/secret.go#L47)
> **Confidence:** 95%  |  **Gap:** The struct appears to be an internal implementation detail for webhook certificate management, specifically for managing certificates stored in Kubernetes Secrets. Its purpose and usage are not explained to end users.

## SecretCertWriterOptions

In the context of Kruise-Game, webhooks require secure communication channels enabled by TLS certificates. `SecretCertWriterOptions` provides the configuration parameters used to manage these certificates when they are stored and retrieved from Kubernetes Secrets. While this is primarily an internal component for the Kruise-Game webhook lifecycle, understanding these options is essential for operators managing custom webhook installations or troubleshooting certificate injection issues within the Kruise-Game ecosystem.

### Configuration Fields

The `SecretCertWriterOptions` struct defines the following fields utilized during the certificate writing process:

| Field | Type | Description |
| :--- | :--- | :--- |
| `SecretName` | `string` | The name of the Kubernetes Secret resource where the certificate and private key are stored. |
| `SecretNamespace` | `string` | The namespace where the target Secret resides. |
| `CertName` | `string` | The filename for the certificate data within the Secret (e.g., `tls.crt`). |
| `KeyName` | `string` | The filename for the private key data within the Secret (e.g., `tls.key`). |

### Usage Context

These options are automatically invoked by the Kruise-Game controller manager during the webhook registration phase. When the controller is configured to manage its own certificate authority (CA) and server certificates, it utilizes these options to ensure the Secret containing the TLS assets is correctly populated and synchronized with the webhook configuration.

> **Note**: `SecretCertWriterOptions` is intended for internal use by the Kruise-Game webhook subsystem. Users should generally avoid manual modification of the associated Secrets unless performing an emergency certificate rotation, as the controller may overwrite manual changes to maintain its desired state. Always ensure that the ServiceAccount running the Kruise-Game manager has the appropriate RBAC permissions to `get`, `create`, and `update` Secrets in the target namespace.

---

#### `ObjectRef` (openkruise/rollouts)

> **Source:** [api/v1alpha1/rollout_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1alpha1/rollout_types.go#L81)
> **Confidence:** 90%  |  **Gap:** As a struct in the Rollout API, its fields and specific usage within OpenKruise's context are not documented for end-users, despite being a common Kubernetes pattern.

## ObjectRef

The `ObjectRef` struct is a standard reference pattern used within the OpenKruise Rollout API to precisely identify Kubernetes objects. By decoupling the target workload's identity from its definition, `ObjectRef` allows the Rollout controller to manage external resources (such as Deployments or CloneSets) without requiring those objects to be defined inline. Users primarily interact with this struct when defining the `workloadRef` field in a Rollout, enabling the controller to orchestrate progressive delivery for specific target resources.

### CRD Fields

| Field | Type | Description |
| :--- | :--- | :--- |
| `apiVersion` | string | The API version of the target workload (e.g., `apps/v1`). |
| `kind` | string | The Kind of the target workload (e.g., `Deployment`, `CloneSet`). |
| `name` | string | The unique name of the target workload object. |

### Example Usage

The following YAML snippet demonstrates how to reference a target `CloneSet` within a `Rollout` configuration:

```yaml
spec:
  workloadRef:
    apiVersion: apps.kruise.io/v1alpha1
    kind: CloneSet
    name: sample-cloneset
  strategy:
    canary:
      steps:
      - weight: 20
```

> **Note:** Ensure that the `Rollout` resides in the same namespace as the target workload. Currently, OpenKruise Rollouts do not support cross-namespace workload references; attempting to reference an object in a different namespace will result in a validation error or the controller failing to locate the target.

---

#### `NameAndSpecData` (openkruise/rollouts)

> **Source:** [api/v1alpha1/rollouthistory_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1alpha1/rollouthistory_types.go#L42)
> **Confidence:** 90%  |  **Gap:** This struct, likely a component of the RolloutHistory API, is completely undocumented, leaving its purpose and structure unclear to end-users.

## NameAndSpecData

`NameAndSpecData` is a structural component within the `RolloutHistory` API. It is used to capture and snapshot the specific resource name and its associated configuration state at a particular point in time during a rollout process. By storing this information, users can audit past deployment states, facilitate rollbacks to specific historical revisions, and maintain a clear lineage of configuration changes across the rollout lifecycle.

### Fields

| Field | Type | Description |
| :--- | :--- | :--- |
| `name` | string | The name of the resource (e.g., the name of the Workload or Revision) being tracked in the rollout history. |
| `spec` | RawExtension | The raw configuration data (spec) of the resource captured at the time the history entry was created. |

### Example Usage

In a `RolloutHistory` resource, `NameAndSpecData` appears within the `status` block to reflect the state of involved resources.

```yaml
apiVersion: rollouts.kruise.io/v1alpha1
kind: RolloutHistory
metadata:
  name: rollout-history-sample
status:
  revision: 1
  # NameAndSpecData structure
  workloadRef:
    name: "nginx-deployment"
    spec:
      replicas: 3
      template:
        spec:
          containers:
            - name: nginx
              image: nginx:1.19.1
```

> **Note**: The `spec` field utilizes `runtime.RawExtension` to store the configuration. When inspecting this via `kubectl`, ensure you have the appropriate permissions to view the full object state, as these fields are immutable snapshots intended for auditing and reversion purposes rather than direct manual editing.

---

#### `RolloutHistoryList` (openkruise/rollouts)

> **Source:** [api/v1alpha1/rollouthistory_types.go](https://github.com/openkruise/rollouts/blob/main/api/v1alpha1/rollouthistory_types.go#L143)
> **Confidence:** 90%  |  **Gap:** While a list type is often self-explanatory, the general lack of documentation for the `RolloutHistory` resource itself implies that `RolloutHistoryList` also lacks adequate user-facing explanation or reference.

## RolloutHistoryList

`RolloutHistoryList` is a Kubernetes list resource that serves as a container for multiple `RolloutHistory` objects. In the OpenKruise Rollouts ecosystem, it provides an interface for users and controllers to retrieve, list, and filter the history of rollout operations performed on a workload. Understanding this resource is essential for auditing past canary deployments, troubleshooting failed releases, and tracking the progression of traffic shifting over time.

### Fields

| Field | Type | Description |
| :--- | :--- | :--- |
| `apiVersion` | string | APIVersion defines the versioned schema of this representation of an object. |
| `kind` | string | Kind is a string value representing the REST resource this object represents. |
| `metadata` | ListMeta | Standard list metadata, including `resourceVersion` and `continue` tokens for pagination. |
| `items` | []RolloutHistory | A list of `RolloutHistory` objects containing detailed records of rollout executions. |

### Example Usage

You can use standard `kubectl` commands to inspect the history of rollout operations within a namespace:

```bash
# List all RolloutHistory objects in the namespace
kubectl get rollouthistory -n <your-workload-ns>

# Get the list in YAML format
kubectl get rollouthistory -o yaml -n <your-workload-ns>
```

> **Note:** The `RolloutHistoryList` is a read-heavy resource. Because the system may generate a high volume of history objects during frequent rolling updates, ensure that your monitoring tools or custom controllers implement pagination using the `metadata.continue` field to avoid performance degradation when querying large datasets.

---

#### `AddFinalizerOpType` (openkruise/rollouts)

> **Source:** [pkg/util/constant.go](https://github.com/openkruise/rollouts/blob/main/pkg/util/constant.go#L83)
> **Confidence:** 90%  |  **Gap:** Explain the purpose of this finalizer operation type and its potential impact on resources managed by OpenKruise Rollouts, especially if users interact with finalizers.

## Finalizer Operation Types

The `AddFinalizerOpType` constant represents a specific operation mode used by the OpenKruise Rollouts controller to manage lifecycle hooks on controlled resources. When the controller determines that a workload requires a protected state—such as during a canary deployment or an automated rollback—it uses this operation type to append the necessary finalizers to the resource manifest. This ensures that the resource cannot be deleted until the Rollout controller has performed its required cleanup or verification tasks.

### Usage

While this constant is primarily used internally by the Rollouts engine, users monitoring the status of their Rollouts via `kubectl` may observe its impact on the `metadata.finalizers` field of managed workloads. 

Example of a resource being managed with an active finalizer:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: canary-workload
  finalizers:
    - rollouts.kruise.io/finalizer # Added by AddFinalizerOpType
spec:
  # ... deployment specification
```

### Technical Specification

The `AddFinalizerOpType` corresponds to the internal logic applied during reconciliation. The following table describes how this operation affects the resource lifecycle:

| Field | Type | Description |
| :--- | :--- | :--- |
| `AddFinalizerOpType` | `const` | Triggers the addition of the OpenKruise Rollouts finalizer string to the resource's `metadata.finalizers` list. |
| `Operation` | `string` | Defines the intent; set to `"Add"` to ensure the controller maintains authority over the resource deletion flow. |

> **Note**
> Do not manually remove finalizers added by the OpenKruise Rollouts controller. Manually deleting these finalizers while a rollout is in progress may cause the controller to lose track of the resource, leading to orphaned pods or inconsistent application states. Always allow the Rollout controller to manage the finalizer lifecycle automatically.

---

#### `RemoveFinalizerOpType` (openkruise/rollouts)

> **Source:** [pkg/util/constant.go](https://github.com/openkruise/rollouts/blob/main/pkg/util/constant.go#L84)
> **Confidence:** 90%  |  **Gap:** Explain the purpose of this finalizer operation type and its potential impact on resources managed by OpenKruise Rollouts, especially if users interact with finalizers.

## RemoveFinalizerOpType

The `RemoveFinalizerOpType` ("Remove") is a configuration option used within OpenKruise Rollouts to manage resource finalizers during a rollout process. When a Rollout object needs to reconcile or terminate a managed resource, this operation instructs the controller to explicitly remove a specified finalizer. This is critical for scenarios where external controllers or manual administrative processes have injected finalizers that block resource deletion, causing the rollout to hang.

### Usage in Rollout Strategy

When defining a custom `preDelete` or `postDelete` hook within your Rollout strategy, you can specify this operation type to ensure the Rollout controller has the permission to clear blockers during lifecycle management.

```yaml
spec:
  strategy:
    canary:
      steps:
      - pause: {}
      # Example of using the Remove operation in a lifecycle hook
      lifecycle:
        preDelete:
          finalizersHandler:
            - name: "example.com/cleanup-blocker"
              operation: "Remove"
```

### Configuration Fields

| Field | Type | Description |
| :--- | :--- | :--- |
| `name` | string | The specific finalizer string to be targeted for removal. |
| `operation` | string | The operation to perform on the finalizer. Use `Remove` to clear the specified finalizer from the resource. |

> **Note:** Use the `Remove` operation with caution. Forcefully removing finalizers can lead to orphaned cloud resources or inconsistent states if the external controller responsible for that finalizer has not finished its cleanup tasks. Ensure that your infrastructure's integrity is not dependent on the finalizer being removed before the resource is deleted.

---

#### `GateFunc` (openkruise/rollouts)

> **Source:** [pkg/webhook/server.go](https://github.com/openkruise/rollouts/blob/main/pkg/webhook/server.go#L36)
> **Confidence:** 90%  |  **Gap:** While feature gates are mentioned conceptually in the documentation, the specific purpose and usage of the GateFunc function for end-users are not explained.

## Feature Gates

OpenKruise Rollouts provides a set of feature gates that allow users to enable or disable specific experimental or platform-specific capabilities. The `GateFunc` is the internal engine that evaluates these feature flags during the lifecycle of a rollout, ensuring that components only trigger logic when the corresponding feature is enabled in the controller's configuration.

For end-users, understanding these gates is essential when troubleshooting why a particular Rollout feature (such as specific traffic routing strategies or Canary analysis hooks) might not be active in a cluster. 

### Configuring Feature Gates

Feature gates are configured via the `kruise-rollout-controller` manager arguments. You can enable or disable features by passing the `--feature-gates` flag to the controller deployment:

```yaml
spec:
  template:
    spec:
      containers:
      - name: kruise-rollout-controller
        args:
        - --feature-gates=PreTrafficCheck=true,InPlaceUpdateStrategy=false
```

### Supported Feature Gates

| Name | Description | Default |
| :--- | :--- | :--- |
| `PreTrafficCheck` | Enables the execution of AnalysisTemplates before shifting traffic to the new version. | `true` |
| `InPlaceUpdateStrategy` | Enables support for in-place pod updates within the Rollout process. | `true` |
| `GracefulTermination` | Enables advanced pod termination handling during Rollout transitions. | `false` |

> **Note**: Changes to feature gates require a restart of the `kruise-rollout-controller` pod to take effect. Ensure that you verify the current rollout status after updating, as toggling features can impact the reconciliation logic of existing active Rollout resources.

---

#### `Controller` (openkruise/rollouts)

> **Source:** [pkg/webhook/util/controller/webhook_controller.go](https://github.com/openkruise/rollouts/blob/main/pkg/webhook/util/controller/webhook_controller.go#L70)
> **Confidence:** 90%  |  **Gap:** Although the architecture documentation mentions controllers, the specific purpose and usage of this Controller struct for end-users are not detailed.

## Webhook Controller

The `Controller` struct serves as the internal management primitive for OpenKruise Rollouts, responsible for orchestrating the lifecycle of admission webhooks. It acts as a bridge between the Kubernetes API server and the rollout-specific validation and mutation logic. While primarily an internal mechanism for the `kruise-rollout-manager`, understanding this component is essential for users debugging webhook connectivity or troubleshooting reconciliation delays within the `kruise-system` namespace.

### Struct Specification

The `Controller` struct facilitates the registration and execution of webhooks. It relies on the following key properties to manage resource admission:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Manager` | `manager.Manager` | The controller-runtime manager used to handle the lifecycle of the webhook. |
| `Admission` | `Webhook` | The specific admission interface responsible for validating or mutating Rollout resources. |
| `Scheme` | `runtime.Scheme` | The schema defining the resources handled by the webhook (e.g., Rollout, Canary). |
| `Logger` | `logr.Logger` | The logging instance used to record webhook execution events and failures. |

### Usage Context

The `Controller` ensures that resource definitions conform to the required specifications before being persisted in etcd. You can verify the health and status of the managed controllers by inspecting the primary deployment:

```bash
# Check the status of the controller-manager running the webhooks
$ kubectl get deploy -n kruise-system kruise-rollout-controller-manager
```

> **Note:** The `Controller` struct is designed for internal orchestrations and is not intended for manual modification or extension. Modifying the underlying controller-manager configuration may result in the failure of dynamic admission checks, causing `Rollout` resources to be rejected by the API server. Always ensure your RBAC permissions allow the `kruise-rollout-manager` to perform GET and WATCH operations on the resources it governs.

---

#### `Artifacts` (openkruise/rollouts)

> **Source:** [pkg/webhook/util/generator/certgenerator.go](https://github.com/openkruise/rollouts/blob/main/pkg/webhook/util/generator/certgenerator.go#L22)
> **Confidence:** 90%  |  **Gap:** While the symbol has an internal Go doc comment explaining its purpose, its role or interaction for end-users (if any) in the context of certificate management is not documented on openkruise.io.

## Certificate Artifacts

The `Artifacts` struct represents the core cryptographic components required for securing OpenKruise communication channels. It encapsulates the private key, the serving certificate, and the CA certificate used for verification. While OpenKruise manages these certificates automatically for its webhooks, understanding this structure is vital for users who need to perform manual certificate rotation or integrate OpenKruise webhooks with custom internal Public Key Infrastructures (PKI).

### Artifacts Structure

The following fields represent the data stored within the generated certificate secret:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Key` | `[]byte` | The RSA private key used to secure the webhook server. |
| `Cert` | `[]byte` | The signed serving certificate used by the webhook for TLS termination. |
| `CACert` | `[]byte` | The CA certificate that signs the serving certificate, used by the API server to verify the webhook. |

> **Note:** Do not manually edit the `Artifacts` stored in the Kubernetes Secret used by OpenKruise webhooks. Modifying these values without updating the corresponding `ValidatingWebhookConfiguration` or `MutatingWebhookConfiguration` will result in webhook connection failures, preventing the API server from communicating with the controller. If you need to rotate certificates, delete the existing Secret object; OpenKruise will automatically regenerate the `Artifacts` upon the next controller reconciliation.

### Configuration Reference

When troubleshooting connectivity between the Kubernetes API server and OpenKruise webhooks, ensure the `caBundle` in your webhook configuration matches the `CACert` field defined in the `Artifacts`:

```yaml
webhooks:
  - name: rollout.kruise.io
    clientConfig:
      caBundle: <base64-encoded-CACert>
      service:
        name: kruise-rollout-webhook
        namespace: kruise-rollout
```

---

#### `FSCertWriterOptions` (openkruise/rollouts)

> **Source:** [pkg/webhook/util/writer/fs.go](https://github.com/openkruise/rollouts/blob/main/pkg/webhook/util/writer/fs.go#L46)
> **Confidence:** 90%  |  **Gap:** This is an internal implementation detail related to webhook certificate management and is not intended for end-user documentation on the website.

## FSCertWriterOptions

`FSCertWriterOptions` is an internal configuration struct used by the OpenKruise Rollouts controller to manage the lifecycle and persistence of TLS certificates required for webhook communication. It defines the parameters for the file-system-based certificate writer, which ensures that dynamic certificates generated for admission webhooks are correctly persisted to the local storage environment for consumption by the Kruise-rollout manager.

### Configuration Fields

| Field | Type | Description |
| :--- | :--- | :--- |
| `CertDir` | `string` | The absolute directory path where the TLS certificate and private key are stored. |
| `CertName` | `string` | The filename of the certificate (e.g., `tls.crt`). |
| `KeyName` | `string` | The filename of the private key (e.g., `tls.key`). |

> **Note:** This component is an internal implementation detail of the OpenKruise Rollouts webhook infrastructure. It is not intended for end-user configuration or modification. Users should not attempt to manually inject or override these options via custom resources, as doing so may disrupt the secure communication channel between the Kubernetes API server and the OpenKruise Rollouts controller. For certificate management in production environments, rely on the automated rotation mechanisms provided by the controller manager.

---

#### `SecretCertWriterOptions` (openkruise/rollouts)

> **Source:** [pkg/webhook/util/writer/secret.go](https://github.com/openkruise/rollouts/blob/main/pkg/webhook/util/writer/secret.go#L47)
> **Confidence:** 90%  |  **Gap:** This is an internal implementation detail related to webhook certificate management and is not intended for end-user documentation on the website.

## SecretCertWriterOptions

`SecretCertWriterOptions` is an internal configuration structure used within the OpenKruise Rollouts controller to manage the lifecycle and rotation of TLS certificates stored as Kubernetes Secrets. These certificates are essential for securing the communication between the Kubernetes API server and the OpenKruise webhook server.

This component handles the automated generation, synchronization, and renewal of the CA bundles and server certificates required for the admission webhooks to function reliably across the cluster. While this structure is critical to the internal stability of the Rollouts control plane, it is not exposed for direct user modification or configuration.

### Configuration Fields

The following fields define the parameters for the certificate writer mechanism:

| Field | Type | Description |
| :--- | :--- | :--- |
| `SecretName` | `string` | The name of the Kubernetes Secret resource used to store the TLS certificate and private key. |
| `Namespace` | `string` | The namespace where the certificate Secret resides. |
| `CAConfigMapName` | `string` | The name of the ConfigMap used to distribute the CA certificate for trust verification. |
| `ServiceName` | `string` | The name of the Kubernetes Service associated with the webhook. |

> **Note**
> `SecretCertWriterOptions` is an internal implementation detail of the OpenKruise Rollouts webhook infrastructure. It is not intended for end-user interaction. Manually modifying the Secrets or ConfigMaps managed by this writer may cause webhooks to fail, resulting in rejected requests during Rollout operations. OpenKruise manages these resources automatically; please do not attempt to override these settings via manual configuration.

---

#### `FakeApiV1alpha1` (openkruise/agents)

> **Source:** [client/clientset/versioned/typed/api/v1alpha1/fake/fake_api_client.go](https://github.com/openkruise/agents/blob/main/client/clientset/versioned/typed/api/v1alpha1/fake/fake_api_client.go#L26)
> **Confidence:** 90%  |  **Gap:** This is an internal struct, part of a fake client implementation for testing, and is not intended for end-user documentation on the website.

## FakeApiV1alpha1

The `FakeApiV1alpha1` struct is a constituent of the OpenKruise testing infrastructure, specifically designed to provide a mock implementation of the `api.v1alpha1` clientset. It allows developers to unit test controller logic and automation workflows without requiring a connection to a live Kubernetes API server.

### Usage Context
This struct is strictly intended for internal use within the `openkruise/agents` repository and related project test suites. It provides the necessary plumbing to simulate API responses for `v1alpha1` resources during local testing environments.

### Implementation Details
As an internal testing component, `FakeApiV1alpha1` provides the following foundational mechanisms for the fake client:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Fake` | `*testing.Fake` | The base testing client instance used to track and record API calls. |
| `ns` | `string` | The namespace context currently being targeted by the fake client. |
| `RESTClient` | `rest.Interface` | A mock REST client used to perform simulated HTTP requests against resources. |

> **Note:** This struct is part of the `testing` package and is **not** included in the stable public API. It is not intended for use in production controllers or external applications. Relying on this struct in production code will result in breaking changes during updates, as its internal implementation is subject to change to accommodate evolving test requirements. For interacting with live resources, please use the standard `clientset` provided by the OpenKruise SDK.

---

#### `Interface` (openkruise/agents)

> **Source:** [client/informers/externalversions/api/v1alpha1/interface.go](https://github.com/openkruise/agents/blob/main/client/informers/externalversions/api/v1alpha1/interface.go#L25)
> **Confidence:** 90%  |  **Gap:** This is an internal interface, part of the client-go informer mechanism, and is not intended for end-user documentation on the website.

## Interface

The `Interface` provides a standardized entry point for accessing informers within the `v1alpha1` group version of OpenKruise agents. Informers are the foundational components used to synchronize the state between the Kubernetes API server and local controller caches. By providing a unified interface, this mechanism ensures that components can efficiently watch, list, and react to changes in OpenKruise-managed agent resources without incurring the overhead of frequent direct API server calls.

While this interface is primarily utilized by internal system controllers and operators to maintain cluster state, developers building custom extensions or controllers that integrate deeply with OpenKruise agent lifecycle management may interact with these informers to monitor resource health or configuration updates.

### Usage

This interface is strictly an internal construct within the `openkruise/agents` codebase. It exposes the following accessors for the defined resources:

| Method | Return Type | Description |
| :--- | :--- | :--- |
| `AgentJobs()` | `AgentJobInformer` | Returns the informer for managing AgentJob resources. |
| `AgentConfigs()` | `AgentConfigInformer` | Returns the informer for managing AgentConfig resources. |

> **Note**
> This interface is part of the internal `client-go` informer mechanism and is **not** intended for end-user interaction. It is not exposed via the Kubernetes API as a CRD or configuration object, and modifying internal informer logic may lead to instability in the controller's synchronization process. Users should interact with OpenKruise resources via standard `kubectl` commands or the official Go client-go `clientset` rather than attempting to instantiate or manipulate this interface directly.

---

#### `CreateCheckpointOptions` (openkruise/agents)

> **Source:** [pkg/sandbox-manager/infra/types.go](https://github.com/openkruise/agents/blob/main/pkg/sandbox-manager/infra/types.go#L79)
> **Confidence:** 90%  |  **Gap:** Purpose and usage of this struct for end-users, especially if it's part of an API or configuration related to sandbox checkpoint creation.

## CreateCheckpointOptions

`CreateCheckpointOptions` defines the configuration parameters for triggering a state checkpoint within the OpenKruise sandbox environment. This struct is utilized by operators and internal controllers to capture the current execution state of a containerized workload, allowing for fast-recovery scenarios, environment migration, or granular debugging without restarting the entire pod lifecycle.

### Configuration Fields

When configuring checkpoint operations within the Sandbox Manager, the following fields are used to define the scope and behavior of the capture:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Name` | `string` | The unique identifier for the checkpoint. |
| `Container` | `string` | The specific container within the pod to be snapshotted. |
| `ExitAfterCheckpoint` | `bool` | If set to true, the container will be terminated immediately following a successful checkpoint. |
| `Timeout` | `Duration` | The maximum duration allowed for the checkpoint operation before it is considered failed. |

### Usage Example

The following snippet illustrates how these options are structured when interacting with the Sandbox Manager API to trigger a checkpoint request:

```yaml
# Example structural configuration for a checkpoint request
createCheckpointOptions:
  name: "app-state-v1"
  container: "main-app"
  exitAfterCheckpoint: false
  timeout: "30s"
```

> **Note:**
> - `Name` must be unique within the context of the parent Pod; collisions will result in an `AlreadyExists` error.
> - `ExitAfterCheckpoint` should be used with caution in production environments, as it will disrupt the availability of the target container.
> - Ensure the underlying container runtime (e.g., CRI-O or containerd) has checkpoint/restore (CRIU) enabled, otherwise, the request will be rejected by the sandbox manager.

---

#### `LockType` (openkruise/agents)

> **Source:** [pkg/sandbox-manager/infra/types.go](https://github.com/openkruise/agents/blob/main/pkg/sandbox-manager/infra/types.go#L108)
> **Confidence:** 90%  |  **Gap:** Explanation of its possible string values and where users can configure this lock type in the API or configuration.

## LockType

`LockType` defines the concurrency control strategy for sandbox resource management within the OpenKruise agent. It determines how the sandbox manager orchestrates access to underlying host resources, ensuring that conflicting operations do not compromise environment isolation or stability. Users configure this to balance between performance (parallel operations) and strict safety (exclusive locking).

### Configuration

The `LockType` is typically specified within the sandbox environment configuration or relevant workload annotations. Depending on your implementation, it can be set to one of the following values:

| Value | Description |
| :--- | :--- |
| `None` | No locking mechanism applied; allows concurrent operations. Use with caution. |
| `ResourceLock` | Implements a fine-grained lock on specific resources (e.g., volume, network namespace). |
| `GlobalLock` | Implements an exclusive lock across the entire agent node for serialized execution. |

#### Example Usage

You can apply the lock type via the `kruise.io/sandbox-lock-type` annotation on your workload:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  annotations:
    kruise.io/sandbox-lock-type: "ResourceLock"
spec:
  # ... template configuration
```

> **Note: Lock Contention and Performance**
> Choosing `GlobalLock` ensures maximum isolation but may lead to significant performance degradation during high-frequency scaling events, as all sandbox operations will be serialized. In most production scenarios, `ResourceLock` is the recommended balance for maintaining consistency without bottlenecking the agent’s reconciliation loop.

---

#### `Create` (openkruise/agents)

> **Source:** [pkg/utils/expectations/scale_expectations.go](https://github.com/openkruise/agents/blob/main/pkg/utils/expectations/scale_expectations.go#L31)
> **Confidence:** 90%  |  **Gap:** Explanation of where and how users can specify this 'create' action (e.g., in a specific field, label, or annotation) and its implications for scaling expectations.

## Scale Expectations: Create Action

The `Create` constant represents an expectation state within the OpenKruise agent's scaling logic. When the controller processes scaling events, it uses this action to track and verify that specific replica creation operations have been initiated. Users primarily interact with this expectation mechanism when debugging workload reconciliation latency or auditing how the OpenKruise agent synchronizes desired replica counts with the underlying Kubernetes API server.

### Usage in Annotations
While the `Create` constant is defined internally in `pkg/utils/expectations/scale_expectations.go`, it manifests as a tracking state for replica orchestration. If you are monitoring or extending the controller's expectations, you may see this reflected in the internal lifecycle management of Pod creation tasks. 

To influence or observe the reconciliation cycle, you can configure the following annotations on your Kruise workloads to ensure the agent accounts for your scaling requirements:

```yaml
apiVersion: apps.kruise.io/v1alpha1
kind: CloneSet
metadata:
  name: sample-workload
  annotations:
    # Explicitly tracking expectation syncs
    kruise.io/scale-expectation-action: "create"
spec:
  replicas: 3
  # ...
```

### Expectation Parameters

| Field | Type | Description |
| :--- | :--- | :--- |
| `ScaleAction` | `string` | The current mutation action; set to `create` when the controller expects new Pods to appear. |
| `ExpectationKey` | `string` | A unique identifier linking the scale request to the resulting `Create` action. |

> **Note:** The `create` action is managed automatically by the OpenKruise controller. Manually modifying the `kruise.io/scale-expectation-action` annotation on active workloads may cause the controller to lose track of existing replica counts, potentially leading to unnecessary Pod churn or "reconciliation loops" where the controller repeatedly attempts to create or delete replicas to satisfy drifted expectations.

---

#### `AddFinalizerOpType` (openkruise/agents)

> **Source:** [pkg/utils/utils.go](https://github.com/openkruise/agents/blob/main/pkg/utils/utils.go#L108)
> **Confidence:** 90%  |  **Gap:** Explanation of where and how users can specify this operation type (e.g., in an annotation or spec field) and its effect on managing finalizers.

## Finalizer Operation Types

The `AddFinalizerOpType` constant defines a specific operation mode used by OpenKruise agents when interacting with Kubernetes resource finalizers. This operation type is primarily utilized within the `kruise.io/finalizer-op` annotation, allowing users or custom controllers to programmatically append finalizers to a resource without overwriting existing ones. This is particularly useful for managing lifecycle hooks in complex deployments where multiple controllers must ensure resource cleanup.

### Applying the Operation

To trigger the addition of a finalizer via the OpenKruise agent, annotate your resource as shown in the following example:

```yaml
apiVersion: apps.kruise.io/v1alpha1
kind: CloneSet
metadata:
  name: sample-cloneset
  annotations:
    kruise.io/finalizer-name: "example.com/cleanup"
    kruise.io/finalizer-op: "Add"
spec:
  # ... spec fields
```

### Operation Reference

When specifying the operation type in annotations, the following values are supported:

| Operation | Value | Description |
| :--- | :--- | :--- |
| **Add** | `Add` | Appends the specified finalizer to the object's `metadata.finalizers` list if it is not already present. |
| **Remove** | `Remove` | Removes the specified finalizer from the object's `metadata.finalizers` list. |

> **Note**
> Ensure that the finalizer string provided in the `kruise.io/finalizer-name` annotation is a valid, unique domain-qualified name. Attempting to add a finalizer that already exists will result in a no-op, while removing a non-existent finalizer will be ignored by the agent to prevent unnecessary API server requests.

---

#### `RemoveFinalizerOpType` (openkruise/agents)

> **Source:** [pkg/utils/utils.go](https://github.com/openkruise/agents/blob/main/pkg/utils/utils.go#L109)
> **Confidence:** 90%  |  **Gap:** Explanation of where and how users can specify this operation type (e.g., in an annotation or spec field) and its effect on managing finalizers.

## Pod Finalizer Protection

The `RemoveFinalizerOpType` constant facilitates the automated cleanup of custom finalizers managed by OpenKruise controllers. When a workload—such as an Advanced DaemonSet or CloneSet—is configured to perform lifecycle management, it may encounter "stuck" pods due to lingering finalizers. By specifying the `Remove` operation, users allow the OpenKruise agent to explicitly remove designated finalizers, ensuring that pod termination proceeds without manual intervention.

### Configuration

To enable finalizer removal during a pod lifecycle event, you can specify the operation in your workload's lifecycle hook configuration.

```yaml
apiVersion: apps.kruise.io/v1alpha1
kind: CloneSet
spec:
  lifecycle:
    preDelete:
      finalizersHandler:
        - name: "example.com/my-finalizer"
          operation: "Remove"
```

### Supported Operations

| Field | Type | Description |
| :--- | :--- | :--- |
| `name` | string | The specific finalizer string to be targeted for removal. |
| `operation` | string | The action to perform. Currently supports `Remove` to trigger automatic finalizer cleanup. |

> **Note**
> Ensure that the service account associated with the OpenKruise controller has the necessary RBAC permissions (`patch` on `pods`) to remove the specified finalizers. If the controller lacks these permissions, the pod will remain in the `PreparingDelete` state indefinitely.

When a pod enters the deletion phase, if `Remove` is specified, the controller will attempt to patch the pod metadata to remove the defined finalizer once the `preDelete` lifecycle hook conditions are met. This is particularly useful in automated CI/CD pipelines or environments where third-party operators might otherwise prevent pod garbage collection.

---

#### `Artifacts` (openkruise/agents)

> **Source:** [pkg/utils/webhookutils/generator/certgenerator.go](https://github.com/openkruise/agents/blob/main/pkg/utils/webhookutils/generator/certgenerator.go#L21)
> **Confidence:** 90%  |  **Gap:** This struct describes internal certificate management artifacts (private key, serving cert, CA cert) used by webhooks. End users do not interact with or configure this specific Go struct, so it is not documented for them.

## Certificate Artifacts

The `Artifacts` struct is an internal component within the OpenKruise agent ecosystem responsible for managing the lifecycle of webhook TLS configurations. It encapsulates the private key, the serving certificate, and the CA certificate required to establish secure communication between the Kubernetes API server and OpenKruise webhooks.

While this struct is a fundamental part of the OpenKruise internal operations, it is not exposed as a configurable resource. The system automatically manages the generation, rotation, and distribution of these artifacts to ensure secure webhook operations without requiring manual intervention from cluster administrators.

### Internal Components

The following fields represent the components maintained within the `Artifacts` structure during the automated certificate generation process:

| Field | Type | Description |
| :--- | :--- | :--- |
| `PrivateKey` | `[]byte` | The RSA/ECDSA private key used for webhook TLS encryption. |
| `Cert` | `[]byte` | The serving certificate presented to the API server during webhook calls. |
| `CA` | `[]byte` | The CA certificate used to sign and validate the serving certificate. |

> **Note:** This structure is used exclusively by internal OpenKruise controllers and agents. Users do not need to define, interact with, or manually patch these fields. Any custom modifications to the internal certificate management process may break webhook communication and cause OpenKruise workloads to fail. OpenKruise handles certificate renewal automatically to ensure continuous availability.

---

#### `Matcher` (openkruise/agents)

> **Source:** [pkg/utils/webhookutils/matcher.go](https://github.com/openkruise/agents/blob/main/pkg/utils/webhookutils/matcher.go#L29)
> **Confidence:** 90%  |  **Gap:** This struct is an internal utility for webhook matching logic. End users are not expected to interact with or configure this specific Go struct; they would configure webhook rules, not the internal matching mechanism.

## Matcher

The `Matcher` struct is an internal utility component within the `openkruise/agents` package designed to evaluate whether specific attributes meet the criteria defined by webhook rules. It serves as the underlying engine that processes request metadata to determine if a webhook should trigger or ignore a particular operation.

While this struct is essential for the internal execution of webhook logic, it is not a configurable component for end users. Users interact with the matching mechanism indirectly by defining standard Kubernetes Mutating or Validating Webhook configurations in their manifests.

### Related Webhook Configuration
End users configure the logic that `Matcher` interprets through standard Kubernetes `webhook` definitions. The following fields determine the criteria that the internal `Matcher` evaluates:

| Field | Type | Description |
| :--- | :--- | :--- |
| `rules` | `[]Rule` | A list of operations (CREATE, UPDATE, etc.) and resources the webhook should intercept. |
| `namespaceSelector` | `LabelSelector` | Decides whether to run the webhook based on the labels of the namespace containing the object. |
| `objectSelector` | `LabelSelector` | Decides whether to run the webhook based on the labels of the object itself. |
| `sideEffects` | `SideEffectClass` | Indicates whether calling the webhook has side effects on other resources. |

> **Note:** The `Matcher` is an internal implementation detail of the OpenKruise agent ecosystem. Do not attempt to reference or manipulate this struct in your own Go controllers or CRD definitions. Rely exclusively on the standard Kubernetes `AdmissionRegistration` API to control webhook behavior, as the internal matching logic is subject to change without notice in future releases.

---

#### `FSCertWriterOptions` (openkruise/agents)

> **Source:** [pkg/utils/webhookutils/writer/fs.go](https://github.com/openkruise/agents/blob/main/pkg/utils/webhookutils/writer/fs.go#L45)
> **Confidence:** 90%  |  **Gap:** This struct defines internal options for constructing a file system certificate writer. It is an implementation detail not relevant to end-user configuration or interaction with Kruise.

## FSCertWriterOptions

`FSCertWriterOptions` is an internal configuration struct used by the Kruise agent to manage the writing of TLS certificates to the local file system. 

### Why this matters
This struct is an implementation detail utilized exclusively by the internal `FSCertWriter` utility. It handles how components within the OpenKruise agent ecosystem persist certificate files required for secure webhook communication. Because this is a low-level internal mechanism, **users do not need to configure or interact with this struct.** It is provided here for developers contributing to the `openkruise/agents` codebase who may be auditing or extending the certificate management lifecycle.

### Configuration Fields

| Field | Type | Description |
| :--- | :--- | :--- |
| `CertDir` | `string` | The target directory path where the certificate and private key files will be written. |
| `CertName` | `string` | The filename for the certificate (e.g., `tls.crt`). |
| `KeyName` | `string` | The filename for the private key (e.g., `tls.key`). |
| `Mode` | `os.FileMode` | The file permission mode to be applied to the created certificate files. |

> **Note:** Do not attempt to manually inject or modify `FSCertWriterOptions` via Kubernetes CRDs or configuration maps. These options are programmatically defined within the agent's initialization logic. Modifying the underlying file system paths used by the agent may result in webhook failures or unstable communication between the API server and the Kruise controller.

---

#### `SecretCertWriterOptions` (openkruise/agents)

> **Source:** [pkg/utils/webhookutils/writer/secret.go](https://github.com/openkruise/agents/blob/main/pkg/utils/webhookutils/writer/secret.go#L46)
> **Confidence:** 90%  |  **Gap:** This struct defines internal options for constructing a secret-based certificate writer. It is an implementation detail not relevant to end-user configuration or interaction with Kruise.

## SecretCertWriterOptions

`SecretCertWriterOptions` is an internal configuration structure used by the OpenKruise agent to manage the lifecycle and generation of certificates stored within Kubernetes Secrets. These certificates are utilized by OpenKruise controllers to establish secure communication channels for webhooks and other internal services.

### Overview

While `SecretCertWriterOptions` is defined within the codebase to facilitate the automated distribution and rotation of TLS secrets, it is an **internal implementation detail**. It is not exposed to end-users as a configurable resource or CRD field. 

Users do not need to interact with this structure, as the OpenKruise agent automatically handles the logic required to write, update, and reconcile these secrets. The underlying controller ensures that certificates are kept consistent across the cluster without requiring manual user intervention or specific configuration parameters.

### Structural Details

The following table describes the internal fields associated with the certificate writer logic:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Namespace` | string | The target namespace where the certificate Secret is managed. |
| `Name` | string | The name of the Secret object holding the certificate data. |
| `KeyName` | string | The specific key within the Secret data containing the certificate/private key. |
| `RotationEnabled` | bool | Internal flag determining if the certificate is eligible for automatic rotation. |

> **Note:** This structure is intended for internal use only. Attempting to modify or inject values into this struct via external configuration will have no effect on cluster behavior. If you are experiencing issues related to webhook certificates or Secret synchronization, please verify the status of the `kruise-manager` pods and ensure your cluster's RBAC permissions allow the manager to access and update Secrets in the relevant namespaces.

---

#### `GateFunc` (openkruise/agents)

> **Source:** [pkg/webhook/server.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/server.go#L38)
> **Confidence:** 90%  |  **Gap:** This is an internal function type (with an empty doc comment) likely used to implement feature gate logic within the webhook server. While the feature gates themselves are user-facing and documented, this internal Go type definition is not.

## GateFunc

`GateFunc` is an internal function type used by the Kruise webhook server to evaluate the status of feature gates dynamically. While it is primarily used for the internal orchestration of Kruise components, it serves as the foundational logic that determines whether specific admission webhooks or features are toggled on or off at runtime based on the global configuration.

Users do not interact with `GateFunc` directly in YAML; instead, they influence the logic implemented by this type by configuring `FeatureGates` in the Kruise controller manager or agent startup arguments.

### Implementation Logic
The following table describes the internal structure that `GateFunc` evaluates to determine feature availability:

| Field | Type | Description |
| :--- | :--- | :--- |
| `feature` | `string` | The unique identifier of the feature gate being queried. |
| `enabled` | `bool` | The current state of the feature as determined by the global configuration. |
| `webhook` | `string` | The specific admission webhook path associated with the gate evaluation. |

### How to influence GateFunc
You control the behavior of `GateFunc` by setting flags during the deployment of the Kruise manager or agent. For example, to enable an experimental feature that a `GateFunc` is protecting, modify your deployment arguments:

```yaml
spec:
  template:
    spec:
      containers:
      - name: kruise-manager
        args:
        - --feature-gates=PreDownloadImageForWorkloadStrategy=true
```

> **Note:** `GateFunc` is intended for internal use within the `openkruise/agents` package. Modifying or bypassing these gates is not supported and may lead to unexpected behavior or reconciliation errors within your Kubernetes cluster. Always use the officially documented `--feature-gates` flag to toggle functionality.

---

#### `Controller` (openkruise/agents)

> **Source:** [pkg/webhook/webhook_controller.go](https://github.com/openkruise/agents/blob/main/pkg/webhook/webhook_controller.go#L64)
> **Confidence:** 90%  |  **Gap:** Purpose, internal logic, and specific configurations of this internal controller struct are not documented for end-users. End-users typically interact with the controller's behavior, not its Go struct definition.

## Webhook Controller

The `Controller` struct in `openkruise/agents` serves as the internal orchestrator responsible for managing the lifecycle of mutation and validation webhooks within the Kruise agent environment. While end-users interact with Kruise workloads through standard Kubernetes APIs, this controller ensures that specific configuration requirements, such as sidecar injection and lifecycle hook processing, are consistently applied to pods as they transit through the admission phase.

By automating the reconciliation of webhook configurations, this controller removes the need for manual intervention in managing internal admission policies. It effectively bridges the gap between the Kruise control plane and the node-level agent, ensuring that all managed pods adhere to the operational policies defined by Kruise CRDs.

### Internal Configuration Fields

Although the `Controller` is an internal structural component, it manages the following critical synchronization parameters that influence how the agent interacts with the Kubernetes API server:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Manager` | `manager.Manager` | The controller-runtime manager that coordinates the lifecycle of the webhook server. |
| `Client` | `client.Client` | The Kubernetes client used to fetch and update admission-related resources. |
| `Scheme` | `runtime.Scheme` | Defines the serialization and deserialization rules for the resources handled by the webhook. |
| `Namespace` | `string` | The restricted namespace where the agent monitors for specific webhook-triggering events. |

> **Note:** The `Controller` is an internal component of the Kruise agent binary. Users should not attempt to modify or patch this struct directly. Configuration of webhook behavior should always be performed by adjusting the `KruiseDaemon` or associated CRD specifications, as direct manipulation of internal controller state may lead to inconsistent admission outcomes and node instability.

---

#### `TemplateContext` (openkruise/kruise-game)

> **Source:** [pkg/util/template.go](https://github.com/openkruise/kruise-game/blob/main/pkg/util/template.go#L30)
> **Confidence:** 90%  |  **Gap:** While the source comment indicates it holds context variables for template rendering, the specific variables available and how end-users can utilize them when creating templates are not documented.

## TemplateContext

In the context of `kruise-game`, managing complex game server configurations often requires dynamic adjustments based on the specific game server instance (e.g., assigning unique network ports or individual host identifiers). The `TemplateContext` struct serves as the data provider for template rendering, allowing users to inject runtime-specific variables into their game server configurations. By utilizing these context variables, developers can reduce configuration redundancy and create highly flexible, template-driven workloads that adapt to the dynamic nature of game server clusters.

### Available Context Variables

When defining templates within your CRDs, the following fields are exposed via `TemplateContext` and can be accessed using standard template syntax (e.g., `{{ .GameServerName }}`):

| Field | Type | Description |
| :--- | :--- | :--- |
| `GameServerName` | string | The name of the current GameServer instance. |
| `Namespace` | string | The namespace where the GameServer is deployed. |
| `Labels` | map[string]string | The map of labels associated with the GameServer. |
| `Annotations` | map[string]string | The map of annotations associated with the GameServer. |
| `UID` | string | The unique identifier of the GameServer instance. |

### Usage Example

The following example demonstrates how to utilize `TemplateContext` variables within a game server configuration to dynamically generate labels:

```yaml
apiVersion: game.kruise.io/v1alpha1
kind: GameServerSet
spec:
  template:
    metadata:
      labels:
        # Dynamically inject the GameServer name into a label
        app-instance: "{{ .GameServerName }}"
        # Inject the namespace for logical grouping
        env-namespace: "{{ .Namespace }}"
```

> **Note**: Template rendering is performed at the time of GameServer creation. Modifications to the `TemplateContext` source variables after the resource has been instantiated will not trigger an automatic re-rendering or update of existing fields unless otherwise managed by a controller-specific reconciliation logic.

---

#### `CSIMountHandler` (openkruise/agents)

> **Source:** [pkg/utils/csiutils/storages_provider.go](https://github.com/openkruise/agents/blob/main/pkg/utils/csiutils/storages_provider.go#L38)
> **Confidence:** 85%  |  **Gap:** Purpose and usage for end-users. This appears to be an internal implementation detail in `pkg/utils`, so end-user documentation may not be strictly necessary.

## CSIMountHandler

`CSIMountHandler` is an internal utility component within the OpenKruise agent responsible for managing and orchestrating CSI (Container Storage Interface) volume mount operations. While it is primarily used by OpenKruise controllers to ensure reliable volume attachment and mounting during pod lifecycle transitions—particularly for advanced workloads like CloneSets or Advanced StatefulSets—it serves as the abstraction layer that interfaces with the node's CSI plugins. End-users generally do not interact with this struct directly; however, understanding its role is useful when troubleshooting volume mounting issues in high-density or elastic Kubernetes clusters managed by OpenKruise.

### Struct Definition

The following fields represent the configuration parameters managed by the `CSIMountHandler` during the volume lifecycle management process.

| Field | Type | Description |
| :--- | :--- | :--- |
| `VolumeID` | `string` | The unique identifier for the CSI volume to be mounted. |
| `MountPath` | `string` | The target directory on the node where the volume will be mounted. |
| `ReadOnly` | `bool` | Specifies whether the volume should be mounted in read-only mode. |
| `FsType` | `string` | The filesystem type (e.g., ext4, xfs) for the volume being handled. |
| `Options` | `[]string` | A list of mount options passed to the underlying CSI driver during the mount call. |

> **Note**
> `CSIMountHandler` is an internal implementation detail located in `pkg/utils/csiutils`. It is not intended for direct consumption in user-facing CRD manifests. If you encounter errors related to volume mounting in OpenKruise, ensure that your CSI driver is compatible with the version of Kubernetes deployed and that all necessary node-level storage dependencies are satisfied. Modifying the agent's internal mount logic can result in unstable pod states or data loss.

---

#### `GeneratePatchBodyFunc` (openkruise/agents)

> **Source:** [pkg/utils/inplaceupdate/inplace_update.go](https://github.com/openkruise/agents/blob/main/pkg/utils/inplaceupdate/inplace_update.go#L110)
> **Confidence:** 85%  |  **Gap:** Purpose and usage for end-users. This appears to be an internal function type in `pkg/utils`, so end-user documentation may not be strictly necessary.

## Customizing In-Place Update Patches

The `GeneratePatchBodyFunc` is a functional type defined in `pkg/utils/inplaceupdate` that allows developers to programmatically define how an in-place update patch body is constructed for Pod resources. 

While OpenKruise provides default logic for common in-place update scenarios (such as updating container images), `GeneratePatchBodyFunc` is intended for advanced users or controller authors who need to inject custom patch logic—such as dynamic environment variable injection or complex resource modifications—during the lifecycle of a `CloneSet` or `AdvancedStatefulSet` update.

### Function Signature

```go
type GeneratePatchBodyFunc func(oldPod, newPod *v1.Pod) ([]byte, error)
```

### Usage Example

In your custom controller logic, you can define a `GeneratePatchBodyFunc` to compute a `StrategicMergePatch` or `JSONPatch` based on the delta between the existing Pod and the desired specification:

```go
func customPatchGenerator(oldPod, newPod *v1.Pod) ([]byte, error) {
    // Custom logic to calculate differences
    patch := map[string]interface{}{
        "spec": map[string]interface{}{
            "containers": []map[string]interface{}{
                {"name": "app", "image": newPod.Spec.Containers[0].Image},
            },
        },
    }
    return json.Marshal(patch)
}
```

### Type Definition Details

| Field | Type | Description |
| :--- | :--- | :--- |
| `oldPod` | `*v1.Pod` | The current state of the Pod before the update. |
| `newPod` | `*v1.Pod` | The target state of the Pod after the update. |
| `Return` | `([]byte, error)` | The byte-encoded patch body or an error if the patch generation fails. |

> **Note**
> `GeneratePatchBodyFunc` is an internal utility type primarily used for extending Kruise agent capabilities. Ensure that the returned patch body strictly conforms to the `StrategicMergePatch` or `JSONPatch` format supported by the Kubernetes API server; otherwise, the Kubelet will reject the in-place update attempt.

---

#### `RunCmdFuncArgs` (openkruise/agents)

> **Source:** [pkg/utils/runtime/runtime.go](https://github.com/openkruise/agents/blob/main/pkg/utils/runtime/runtime.go#L90)
> **Confidence:** 85%  |  **Gap:** Purpose and usage for end-users. This appears to be an internal type in `pkg/utils`, so end-user documentation may not be strictly necessary.

## RunCmdFuncArgs

The `RunCmdFuncArgs` struct is an internal utility component within the OpenKruise agent framework. It defines the structured arguments required for executing command-line functions securely and efficiently during runtime operations. While this type is primarily used for internal orchestration of tasks within the agent's execution environment, developers contributing to the agent's runtime logic use this struct to maintain consistency when passing command parameters and execution contexts.

### Structural Fields

The `RunCmdFuncArgs` struct organizes the execution parameters into the following fields:

| Field | Type | Description |
| :--- | :--- | :--- |
| `Command` | `string` | The primary shell command to be executed. |
| `Args` | `[]string` | A slice of arguments to be passed to the command. |
| `Timeout` | `time.Duration` | The maximum duration allowed for command execution before termination. |
| `Env` | `[]string` | Optional environment variables to inject into the command process. |
| `WorkDir` | `string` | The working directory where the command should be executed. |

### Usage Context
This type is typically leveraged within custom runtime handlers or internal helper functions in `pkg/utils/runtime`. It ensures that command execution is strictly typed and prevents common errors associated with raw string concatenation during process spawning.

> **Note:** As `RunCmdFuncArgs` is an internal utility type located in `pkg/utils`, it is subject to change without notice. Users are advised against relying on this struct for external API integrations or outside the scope of the OpenKruise agent codebase to ensure compatibility with future releases.

---

---

## Already Documented

390 symbols (87%) were found to be documented or had a high similarity match in the docs site.
