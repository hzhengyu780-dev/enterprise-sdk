# Enterprise SDK

**Version:** 0.1.0  
**Status:** Draft  
**Primary Language:** Python  

Enterprise SDK implements reusable, company-neutral capabilities defined by approved Enterprise Specifications.

## Boundary

The SDK may own:

- artifact and manifest validation;
- loop, retry, budget, duplicate, and progress guards;
- evidence and trace primitives;
- adapter interfaces;
- reusable Factory Construction Skill implementations;
- company-neutral Deliverable Runtime Capabilities.

The SDK must not own:

- company business meaning;
- Company Workflows or Company Agents;
- company dictionaries, mappings, policies, permissions, state, or credentials;
- Project Context or approved architecture;
- a live Factory control dependency required by Company Runtime.

## Code Classes

Some SDK code is Factory Internal Code. Some is a Deliverable Runtime Capability. Every downstream use must classify the artifact explicitly.

## CLI

```powershell
ees validate --schema ..\enterprise-specification\schemas\company_world.schema.json --artifact company_world.json
ees validate-manifest --schema ..\enterprise-specification\schemas\company_project_manifest.schema.json --artifact company_project_manifest.json
```

The validator intentionally reads schemas from Enterprise Specification. The SDK does not maintain competing schema copies.

## Skills

- `company-world-construction`
- `decision-point-design`
- `company-workflow-specification`
- `company-project-implementation`
- `company-project-review-and-promotion`

Each Skill operates under the active Factory role and contract. Skills do not create authority.

## Development

```powershell
python -m unittest discover -s tests -v
```

---

# 中文说明

Enterprise SDK只实现公司无关的通用能力。所有公司业务含义、流程、Agent、映射、权限、状态和配置必须留在独立Company Project。SDK通过读取Enterprise Specification的Schema进行验证，不复制上游权威定义。
