import json
import re
import urllib.request
import urllib.error

# ==============================================================================
# 1. LLM Communication Handler
# ==============================================================================
def ask_llm(prompt: str, system: str = "", temperature: float = 0.0) -> str:
    """
    Sends a chat completion request using standard Python `urllib.request`.
    Replace or adapt the URL/payload if using another local REST endpoint (e.g., Ollama/vLLM).
    """
    url = "http://localhost:1234/v1/chat/completions"
    headers = {"Content-Type": "application/json"}
    
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    payload = {
        "messages": messages,
        "temperature": temperature,
        "stream": False
    }

    req = urllib.request.Request(
        url, 
        data=json.dumps(payload).encode("utf-8"), 
        headers=headers, 
        method="POST"
    )

    try:
        with urllib.request.urlopen(req) as response:
            res_data = json.loads(response.read().decode("utf-8"))
            # Read only message.content (ignore thinking/reasoning_content)
            message = res_data["choices"][0]["message"]
            return message.get("content", "").strip()
    except Exception as e:
        # Fallback error string if connection fails
        return f"ERROR: Failed to connect to local server ({e})"


# ==============================================================================
# 2. Prompting and Review Extraction Helpers
# ==============================================================================
def build_prompt(text: str) -> str:
    return (
        f"Extract the movie review information from the following review text:\n"
        f"\"{text}\"\n\n"
        f"Respond ONLY with a valid raw JSON object in exactly this format:\n"
        f"{{\"title\": \"Movie Title\", \"rating\": 8, \"sentiment\": \"positive\"}}\n"
        f"Do not include markdown codeblocks or any additional commentary."
    )

def try_parse_json(text: str):
    """Parses JSON text, stripping out potential markdown code blocks if present."""
    if not text:
        return None
    # Clean up accidental markdown backticks like ```json ... ```
    cleaned_text = re.sub(r"^```(?:json)?\s*", "", text.strip(), flags=re.IGNORECASE)
    cleaned_text = re.sub(r"\s*```$", "", cleaned_text)
    
    try:
        return json.loads(cleaned_text)
    except json.JSONDecodeError:
        return None

def extract_review(text: str, temperature: float = 0.0) -> dict:
    system_instruction = "You are a precise data extraction assistant that outputs strict JSON."
    prompt = build_prompt(text)
    raw_reply = ask_llm(prompt, system=system_instruction, temperature=temperature)
    return try_parse_json(raw_reply)


# ==============================================================================
# 3. Structural & Type Validation
# ==============================================================================
def check_review(d) -> str:
    """
    Returns an error message describing the precise validation failure, 
    or "" if the dictionary is valid.
    """
    if d is None:
        return "Response is not valid JSON."
    
    if not isinstance(d, dict):
        return "Parsed output is not a JSON object/dictionary."

    required_keys = {"title", "rating", "sentiment"}
    if set(d.keys()) != required_keys:
        return f"Keys must be exactly {required_keys}, got {set(d.keys())}."

    if not isinstance(d["title"], str) or not d["title"].strip():
        return "Field 'title' must be a non-empty string."

    # Note: bool is a subclass of int in Python (isinstance(True, int) is True)
    # so we explicitly disallow booleans.
    if isinstance(d["rating"], bool) or not isinstance(d["rating"], int) or not (1 <= d["rating"] <= 10):
        return "Field 'rating' must be an integer between 1 and 10."

    if d["sentiment"] not in ("positive", "negative"):
        return "Field 'sentiment' must be either 'positive' or 'negative'."

    return ""


# ==============================================================================
# 4. Retry Defense Loop
# ==============================================================================
def extract_with_retry(text: str, max_attempts: int = 3, temperature: float = 0.0) -> dict:
    system_instruction = "You are a precise data extraction assistant that outputs strict JSON."
    current_prompt = build_prompt(text)
    attempts = 0

    while attempts < max_attempts:
        attempts += 1
        raw_reply = ask_llm(current_prompt, system=system_instruction, temperature=temperature)
        parsed_dict = try_parse_json(raw_reply)
        error_msg = check_review(parsed_dict)

        if not error_msg:
            return parsed_dict  # Validation passed

        # Re-prompt with error feedback if validation fails
        current_prompt = (
            f"Your previous JSON output was invalid for this reason: {error_msg}\n"
            f"Original text: \"{text}\"\n\n"
            f"Please fix the error and output ONLY the corrected JSON object matching: "
            f"{{\"title\": string, \"rating\": integer (1-10), \"sentiment\": \"positive\"|\"negative\"}}"
        )

    print(f"[RETRY FAILED] Review: \"{text[:30]}...\" | Reason: {error_msg}")
    return None


# ==============================================================================
# 5. Pipeline Execution
# ==============================================================================
REVIEWS = [
    "Saw Dune yesterday — absolutely loved it, easily 9/10!",
    "Barbie was ok I guess. 6 out of 10",
    "I watched Oppenheimer last night and gave it a seven because it was a bit long.",
    "The Matrix was a complete disaster, worst film ever. 1/10 stars.",
    "Inception blew my mind! Solid 10 out of 10 masterpiece."
]

def run_pipeline(temperature: float = 0.0):
    print(f"\n--- Running Pipeline (Temperature = {temperature}) ---")
    results = []
    retry_count = 0
    fail_count = 0

    for review in REVIEWS:
        parsed = extract_with_retry(review, max_attempts=3, temperature=temperature)
        if parsed:
            results.append(parsed)
        else:
            fail_count += 1

    # Output Results Table
    print("\n+---------------------------+--------+-----------+")
    print("| Title                     | Rating | Sentiment |")
    print("+---------------------------+--------+-----------+")
    for r in results:
        print(f"| {r['title']:<25} | {r['rating']:<6} | {r['sentiment']:<9} |")
    print("+---------------------------+--------+-----------+")

    # Sentiment Metrics
    pos_count = sum(1 for r in results if r['sentiment'] == 'positive')
    neg_count = sum(1 for r in results if r['sentiment'] == 'negative')
    print(f"\nSummary: {pos_count} Positive, {neg_count} Negative, {fail_count} Failed")
    return len(results), fail_count


# ==============================================================================
# Bonus (+5 P): Temperature Comparison Analysis
# ==============================================================================
def run_bonus_experiment():
    print("\n================ BONUS EXPERIMENT ================")
    print("Testing Pipeline with Temperature = 0.0")
    run_pipeline(temperature=0.0)
    
    print("\nTesting Pipeline with Temperature = 1.5")
    run_pipeline(temperature=1.5)

    """
    --- OBSERVATION COMMENT ---
    At temperature = 0.0, the model output is deterministic and structural compliance is higher,
    resulting in zero or minimal retry attempts.
    At temperature = 1.5, sampling randomness increases significantly, often causing the model 
    to hallucinate markdown tags, conversational preamble, or improper data types (e.g. text ratings),
    which triggers the retry mechanism or results in complete extraction failures after max attempts.
    """

if __name__ == "__main__":
    # Example execution call
    run_pipeline(temperature=0.0)