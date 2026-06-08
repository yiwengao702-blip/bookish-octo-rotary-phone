from langchain_core.runnables import RunnableLambda

def extract_domain(url):
    return url.split('//')[-1].split('/')[0]

def add_protocol(domain):
    return f"http://{domain}"

domain_extractor = RunnableLambda(extract_domain)
protocol_adder = RunnableLambda(add_protocol)

url_processor = domain_extractor | protocol_adder
result = url_processor.invoke("https://www.123.com/path")
print(result)

