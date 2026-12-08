import argparse, sys, ollama

parser = argparse.ArgumentParser()
parser.add_argument("prompt", type=str, nargs="?", default=None, help="text")
parser.add_argument("--fitxer", type=str, default=None)
parser.add_argument("--model", type=str, default="gemma3:4b")
parser.add_argument("--vegades", type=int, default=5)
parser.add_argument("--temperature", type=float, default=1.0)
parser.add_argument("--seed", type=int, default=None)
parser.add_argument("--top_k", type=int, default=None)
parser.add_argument("--top_p", type=float, default=None)
parser.add_argument("--num_predict", type=int, default=None)
parser.add_argument("--num_ctx", type=int, default=None)

if len(sys.argv) == 1:
    parser.print_help()
    sys.exit(0)

args = parser.parse_args()

if args.fitxer is not None:
    with open(args.fitxer, "r", encoding="utf-8") as f:
        prompt_text = f.read()
    print("Fitxer:", args.fitxer)
elif args.prompt is not None:
    prompt_text = args.prompt
    print("Prompt:", prompt_text)
else:
    parser.print_help()
    sys.exit(0)

print("Model:", args.model)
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
if args.num_ctx is not None:
    print("Num_ctx:", args.num_ctx)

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
    if args.num_ctx is not None:
        options["num_ctx"] = args.num_ctx
    r = ollama.generate(model=args.model, prompt=prompt_text, options=options)
    eval_count = r.get("eval_count", 0)
    eval_duration = r.get("eval_duration", 0)
    tps = (eval_count / eval_duration * 1e9) if eval_duration else 0
    print(f"{i+1}. {r['response'].strip()}")
    print(f"Tokens del prompt (prompt_eval_count): {r.get('prompt_eval_count')}")
    print(f"Tokens generats (eval_count): {eval_count}")
    print(f"Tokens per segon: {tps:.2f}")