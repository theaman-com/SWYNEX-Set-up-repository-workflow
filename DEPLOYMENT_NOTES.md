# Task 4: Deployment and Rollback Validation

## Assumptions & Decisions
- All deployment and rollback steps are simulated safely inside GitHub Actions using Docker (`swynex-demo:v1`) with no external cloud infrastructure or secrets.
- Only supplied practice inputs (`practice-data.csv`, `mock-input.json`) and `tests/validate_pipeline.py` are used.
- A failed v2 release is simulated to demonstrate automated rollback back to the last known stable container image (`v1`).

## Limitations
- No live production server, Kubernetes cluster, or external traffic routing is used (simulated CI/CD environment only).
- Rollback restores the local Docker tag `v1` and re-runs the validation script rather than reverting live database state.
- 
