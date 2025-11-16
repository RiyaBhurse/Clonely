# agent/dom_extractor.py
from bs4 import BeautifulSoup, Comment
import re
import os

ALLOWED_TAGS = {
    "div","span","a","ul","ol","li","button","img","svg","path",
    "h1","h2","h3","h4","h5","h6","p","strong","em","b","i",
    "input","textarea","select","option","label","header","footer",
    "main","section","article","nav","figure","figcaption","br"
}
ALLOWED_ATTRS = {"class","id","src","alt","href","title","role","aria-label","aria-hidden","style","type","value","placeholder"}

def remove_event_handlers(tag):
    # remove attributes that start with on*
    for attr in list(tag.attrs):
        if attr.lower().startswith("on"):
            del tag.attrs[attr]

def sanitize_html(raw_html: str) -> str:
    soup = BeautifulSoup(raw_html, "html.parser")

    # remove scripts, iframes, forms, link rel=import, meta with refresh, and comments
    for bad in soup(["script", "iframe", "form", "link", "meta", "style"]):
        try:
            bad.decompose()
        except:
            pass

    for comment in soup.find_all(string=lambda text: isinstance(text, Comment)):
        comment.extract()

    # walk and sanitize tags & attrs
    for tag in soup.find_all(True):
        # if tag not allowed, replace with div while preserving children
        if tag.name not in ALLOWED_TAGS:
            tag.name = "div"

        # remove dangerous attributes
        remove_event_handlers(tag)

        # filter attributes
        attrs = dict(tag.attrs)
        for a in list(attrs.keys()):
            if a not in ALLOWED_ATTRS:
                del tag.attrs[a]
            else:
                # sanitize href/src to be absolute if needed or keep as is
                # strip javascript: URIs
                if a in ("href","src"):
                    val = tag.attrs.get(a, "")
                    if isinstance(val, str) and val.strip().lower().startswith("javascript:"):
                        del tag.attrs[a]
                # sanitize style by removing url(...) occurrences
                if a == "style":
                    safe_style = re.sub(r'url\([^)]*\)', '', tag.attrs.get("style",""))
                    tag.attrs["style"] = safe_style

    # return prettified HTML string
    return str(soup.body or soup)

def write_sanitized_html(raw_html: str, out_path: str):
    safe_html = sanitize_html(raw_html)
    # ensure public dir exists
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        # write minimal HTML wrapper so it can be fetched directly
        f.write("<!doctype html>\n<html>\n<head>\n<meta charset='utf-8'>\n")
        f.write("<meta name='viewport' content='width=device-width,initial-scale=1'>\n")
        f.write("</head>\n<body>\n")
        f.write(safe_html)
        f.write("\n</body>\n</html>")
