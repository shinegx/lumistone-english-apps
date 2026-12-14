import json,os,sys
APP=os.path.expanduser("~/workspace/lumistone-apps/sm2/unit9-holiday-plans")
clips=json.load(open(os.path.join(APP,"assets/audio/manifest.json")))
ids=list(clips)
shard=int(sys.argv[1]); nsh=int(sys.argv[2])
mine=ids[shard::nsh]
os.environ["VERIFY_OUT"]=os.path.join(APP,f"tools/audio_verification_shard{shard}.json")
sys.argv=[sys.argv[0]]+mine
exec(open(os.path.join(APP,"tools/verify_audio.py")).read())
