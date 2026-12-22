import json, urllib.request, urllib.error, sys, os
V={'F':'cgSgspJ2msm6clMCkdW9','M':'IKne3meq5aSn9XLyUdCD'}
OUT='/home/user/hoiuyy/vh-voices'
only=set(sys.argv[1:])
for ln in open('lines.txt',encoding='utf8'):
    k,g,lang,text=ln.rstrip('\n').split('|',3)
    if only and k not in only: continue
    body={"text":text,"model_id":"eleven_v4","voice_settings":{"stability":0.35,"similarity_boost":0.75,"style":0.6,"use_speaker_boost":True}}
    if lang: body["language_code"]=lang
    req=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V[g]}?output_format=mp3_22050_32',
        data=json.dumps(body).encode(),headers={'xi-api-key':'proxy-injected','Content-Type':'application/json'})
    try:
        b=urllib.request.urlopen(req,timeout=120).read()
        open(f'{OUT}/{k}.mp3','wb').write(b); print(k,len(b),flush=True)
    except urllib.error.HTTPError as e:
        print('ERR',k,e.code,e.read()[:300],flush=True)
