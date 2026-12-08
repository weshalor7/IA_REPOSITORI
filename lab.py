import argparse, sys, ollama

parser = argparse.ArgumentParser()
parser.add_argument("prompt", type=str, help="text")
parser.add_argument("--vegades", type=int, default=5)
parser.add_argument("--temperature", type=float, default=1.0)
parser.add_argument("--seed", type=int, default=None)

if len(sys.argv) == 1:
    parser.print_help()
    sys.exit(0)

args = parser.parse_args()

print("Prompt:", args.prompt)
print("Vegades:", args.vegades)
print("Temperature:", args.temperature)

if args.seed is not None:
    print("Seed:", args.seed)
    
print("")

for i in range(args.vegades):
    options = {"temperature": args.temperature}
    if args.seed is not None:
        options["seed"] = args.seed
    r = ollama.generate(model="gemma3:4b", prompt=args.prompt, options=options)
    print(f"{i+1}. {r['response'].strip()}")
