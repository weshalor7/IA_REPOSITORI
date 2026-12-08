import argparse, sys, ollama

parser = argparse.ArgumentParser()
parser.add_argument("prompt", type=str, help="text")
parser.add_argument("--vegades", type=int, default=5)
parser.add_argument("--temperature", type=float, default=1.0)
parser.add_argument("--seed", type=int, default=None)
parser.add_argument("--top_k", type=int, default=None)
parser.add_argument("--top_p", type=float, default=None)
parser.add_argument("--num_predict", type=int, default=None)

if len(sys.argv) == 1:
    parser.print_help()
    sys.exit(0)

args = parser.parse_args()

print("Prompt:", args.prompt)
print("Vegades:", args.vegades)
print("Temperature:", args.temperature)

if args.seed is not None:
    print("Seed:", args.seed)
if args.top_k is not None:
    print("Top_k:", args.top_k)
if args.top_p is not None:
    print("Top_p:", args.top_p)
if args.num_predict is not None:
    print("Num_predict:", args.num_predict)

print("")

for i in range(args.vegades):
    options = {"temperature": args.temperature}
    if args.seed is not None:
        options["seed"] = args.seed
    if args.top_k is not None:
        options["top_k"] = args.top_k
    if args.top_p is not None:
        options["top_p"] = args.top_p
    if args.num_predict is not None:
        options["num_predict"] = args.num_predict
    r = ollama.generate(model="gemma3:4b", prompt=args.prompt, options=options)
    print(f"{i+1}. {r['response'].strip()}")
    print(f"Tokens generats: {r.get('eval_count')}")