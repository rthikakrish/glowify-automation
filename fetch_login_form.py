import urllib.request

url = 'https://glowify-cosmetics-site.onrender.com/accounts/login/'
html = urllib.request.urlopen(url, timeout=20).read().decode('utf-8', 'replace')

# Find the auth-right div which contains the login form
idx = html.lower().find('auth-right')
if idx > -1:
    print(html[idx-500:idx+3000])
else:
    # Try finding by form
    idx = html.lower().find('<form method="post"')
    if idx > -1:
        print(html[idx:idx+2500])
    else:
        print("Form not found, searching for email...")
        idx = html.lower().find('type="email"')
        print(html[max(0, idx-500):idx+2000])
