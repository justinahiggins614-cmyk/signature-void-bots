#!/usr/bin/env python3
import sys,json
s=' '.join(sys.argv[1:]) or 'Void Bots'
print(json.dumps({'subject':s,'gauntlet':'Void Bots','forms':['normal','2.0','phone'],'databases':4,'simulator':'honestly labeled'},indent=2))
