import urllib.request
import json

try:
    req = urllib.request.Request('https://raw.githubusercontent.com/mledoze/countries/master/countries.json')
    with urllib.request.urlopen(req) as r:
        data = json.loads(r.read().decode())
        
    results = []
    # Codes for commonly accepted non-UN but 'country' level entities (Palestine, Taiwan, Vatican, Kosovo, Western Sahara)
    allowed_extras = {'ps', 'tw', 'va', 'xk'}
    
    for c in data:
        name = c.get('name', {}).get('common', '')
        region = c.get('region', 'Unknown')
        code = c.get('cca2', '').lower()
        independent = c.get('independent', False)
        
        if not name or not code or region == 'Antarctic': continue
        
        # Accept if independent OR explicitly allowed
        if independent or code in allowed_extras:
            name = name.replace('"', "\\'")
            region = region.replace('"', "\\'")
            results.append((name, region, code))
        
    results.sort(key=lambda x: x[0])
    
    js = "const worldData = [\n"
    for r in results:
        js += f'    {{ state: "{r[1]}", capital: "{r[0]}", code: "{r[2]}" }},\n'
    js = js.rstrip(',\n') + "\n];"
    
    with open(r"c:\Users\Bax\Desktop\github repos\karpathy-jobs\GEO GAME\countries_generated.js", "w", encoding="utf-8") as f:
        f.write(js)
        
    print(f"Successfully generated JS array with {len(results)} countries.")
except Exception as e:
    print(f"Error: {e}")
