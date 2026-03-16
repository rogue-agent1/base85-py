#!/usr/bin/env python3
"""Base85 (Ascii85) encoder/decoder."""
import argparse,base64,sys
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest="cmd")
    a=sub.add_parser("encode");a.add_argument("input",nargs="?")
    a=sub.add_parser("decode");a.add_argument("input",nargs="?")
    args=p.parse_args()
    if args.cmd=="encode":
        data=(args.input or sys.stdin.read()).encode();print(base64.a85encode(data).decode())
    elif args.cmd=="decode":
        data=(args.input or sys.stdin.read()).encode();print(base64.a85decode(data).decode())
if __name__=="__main__": main()
