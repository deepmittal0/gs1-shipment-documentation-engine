import argparse
def check_digit(body: str) -> str:
    if not body or not body.isascii() or not body.isdigit():
        raise ValueError("ASCII digits required")
    return str((-sum(int(c)*(3 if i%2==0 else 1) for i,c in enumerate(reversed(body))))%10)
def valid(value: str) -> bool:
    return len(value) in (13,14,18) and value.isascii() and value.isdigit() and value[-1]==check_digit(value[:-1])
def main():
    p=argparse.ArgumentParser()
    p.add_argument("identifier",nargs="+")
    for item in p.parse_args().identifier:
        print(item, "valid" if valid(item) else "invalid")
if __name__=="__main__": main()
