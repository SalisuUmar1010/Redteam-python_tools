import html

print("=== GWADIN CROSS-SITE SCRIPTING (XSS) ===")
comment = input("Rubuta sharhinka (ko gwada <script>alert('XSS')</script>): ")

# 1. Shafin da ba shi da tsaro (Yana barin lambar ta wuce kai-tsaye)
print("\n[1. Shafi Mara Tsaro]:")
if "<script>" in comment.lower():
    print(f"[!] HATSARI: Browser ta kunna lambar hacker -> {comment}")
else:
    print(f"Sharhin da ya fito: {comment}")

# 2. Shafin da yake da tsaro (Yana maida < > zuwa rubutu na yau da kullum)
safe_comment = html.escape(comment)
print("\n[2. Shafi Mai Tsaro (HTML Escaped)]:")
print(f"Sharhin da ya fito a tsaftace: {safe_comment}")
