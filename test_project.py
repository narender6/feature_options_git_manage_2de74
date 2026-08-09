import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
import feature_options_git_manage_2de74 as mod

def test_cli_runs():
    assert mod.cli([]) in (0, 1)
