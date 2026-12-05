import pytest
import mobile.camzoom as mod

CASES = [
    ("cmz_smooth_lens", (1,)),
    ("cmz_pre_switch", (1,)),
    ("cmz_touch_focus", (1,)),
    ("cmz_lowlight_contrast", (1,)),
    ("cmz_record_zoom", (1,)),
    ("cmz_stabilize", (1,)),
    ("load_camzoom", (1,)),
    ("build_camzoom", (1,)),
    ("render_camzoom", (1,)),
    ("validate_camzoom", (1,)),
    ("metrics_camzoom", (1,)),
    ("audit_camzoom", (1,)),
    ("fallback_camzoom", (1,)),
    ("determinism_camzoom", (1,)),
    ("replay_camzoom", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
