import pytest
import game.rally as mod

CASES = [
    ("pacenote_distance_resample", (1,)),
    ("stage_state_snapshot", (1,)),
    ("odom_fusion_invalidate", (1,)),
    ("surface_material_clear", (1,)),
    ("ghost_sample_commit_gate", (1,)),
    ("stage_reset_idempotent", (1,)),
    ("load_rally", (1,)),
    ("drive_stage", (1,)),
    ("call_pacenote", (1,)),
    ("present_rally", (1,)),
    ("validate_rally", (1,)),
    ("metrics_rally", (1,)),
    ("audit_rally", (1,)),
    ("fallback_rally", (1,)),
    ("determinism_rally", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
