import urllib.request
import json

def check(url, obj_key):
    print(f"Checking {url}")
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla'})
    with urllib.request.urlopen(req) as r:
        data = json.loads(r.read().decode())
        geoms = data['objects'][obj_key]['geometries']
        print(f"Total geoms: {len(geoms)}")
        for i in range(3):
            print(geoms[i].get('properties', geoms[i].get('id', 'no id or props')))
        print("-------")

try:
    check('https://unpkg.com/us-atlas@3.0.0/states-10m.json', 'states')
    check('https://unpkg.com/world-atlas@2.0.2/countries-110m.json', 'countries')
except Exception as e:
    print(e)
