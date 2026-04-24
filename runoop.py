import requests

url = "https://brightloans.in/login-sbm"

payload = {
  'mobile': "6001518010",
  'current_page': "login",
  'is_existing_customer': "2",
  'device_id': "6850fea41879be2cae85beaa49339ef8"
}

headers = {
  'User-Agent': "Mozilla/5.0 (Linux; Android 9; Redmi 6A Build/PPR1.180610.011) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.7204.179 Mobile Safari/537.36",
  'Accept': "application/json, text/javascript, */*; q=0.01",
  'Accept-Encoding': "gzip, deflate, br, zstd",
  'sec-ch-ua-platform': "\"Android\"",
  'X-Requested-With': "XMLHttpRequest",
  'sec-ch-ua': "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Android WebView\";v=\"138\"",
  'sec-ch-ua-mobile': "?1",
  'Origin': "https://brightloans.in",
  'Sec-Fetch-Site': "same-origin",
  'Sec-Fetch-Mode': "cors",
  'Sec-Fetch-Dest': "empty",
  'Referer': "https://brightloans.in/apply-now?utm_source=Google&utm_medium=P-Max&utm_campaign=BL_Pmax_Lead_19Jan&gad_source=1&gad_campaignid=23476371242&gbraid=0AAAABBUNTYlLuZsLGXvuYePLZskr8IVgC&gclid=EAIaIQobChMIzLn346mmkwMV55RQBh0a7jACEAAYAyAAEgLtqvD_BwE",
  'Accept-Language': "en-IN,en-US;q=0.9,en;q=0.8",
  'Cookie': "ci_session=nobb6u8sdop6ubv25cibhu5h1k7hn7nq; _fbp=fb.1.1773729832182.107370353225167332"
}

response = requests.post(url, data=payload, headers=headers)

print(response.text)
