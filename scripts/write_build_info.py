from datetime import datetime, timezone
import json, os
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'website/dist/build-info.json'
p.write_text(json.dumps({'commit':os.environ.get('GITHUB_SHA','local'),'built_at':datetime.now(timezone.utc).isoformat(),'repository':'https://github.com/orbitfold/quantumcomputingcourse'},indent=2)+'\n')
