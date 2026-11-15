# Experiment 30 — Autoregressive Generation and Sampling

## Goal

How does a trained language model actually produce text?

Experiment 29 trained a tiny Transformer on `hello`. This experiment uses that trained model to **generate** text one token at a time, using two decoding strategies:

```text
greedy decoding   → always take the most probable token
sampling          → draw a token according to the probabilities
```

---

## Previous knowledge

```text
training loop            (Experiment 29)
logits from the LM head  (Experiment 24)
softmax → probabilities  (Experiment 25)
shifted targets          (Experiment 26)
```

The model architecture and training section of `main.py` are review. They exist only to produce a model that has learned something.

## New concepts

```text
autoregressive generation
greedy decoding
sampling
the generated token becomes the next input
```

---

## How it works

Training data (shifted targets):

```text
input:   h e l l
target:  e l l o

"h"    → "e"
"he"   → "l"
"hel"  → "l"
"hell" → "o"
```

Generation starts from `"h"` and repeats:

```text
current context
→ model(context)
→ logits for every context position
→ logits[-1]
→ softmax
→ next-token distribution
→ choose token
→ append token (torch.cat)
→ new context
→ repeat
```

Applied to this run:

```text
"h"    → "e" → "he"
"he"   → "l" → "hel"
"hel"  → "l" → "hell"
"hell" → "o" → "hello"
```

Tensor shapes through the model (vocabulary of 28 characters, embedding size 16, context length `T`):

```text
token_ids                  (T,)
embeddings                 (T, 16)
after batch dimension      (1, T, 16)
causal mask                (T, T)
after attention / FFN      (1, T, 16)
logits (batch)             (1, T, 28)
logits (returned)          (T, 28)
logits[-1]                 (28,)
probabilities              (28,)
```

Logits are raw scores, **not** probabilities. `softmax(logits)` produces probabilities.

---

## Training vs generation

```text
TRAINING
context + known correct targets
→ logits → loss → backward → optimizer.step()
→ weights change

GENERATION
context only (no target)
→ logits[-1] → probabilities → choose token → append → repeat
→ weights do NOT change
```

Related switches in the code:

```text
model.eval()     → layers with training/inference behavior use evaluation mode
torch.no_grad()  → PyTorch does not build the gradient graph
```

`model.eval()` does not disable gradients by itself.

---

## Why `logits[-1]`

For context `"hel"` the model returns three rows, one per prefix:

```text
"h"   → scores for the token after "h"
"he"  → scores for the token after "he"
"hel" → scores for the token after "hel"
```

During generation the full context is already known. Only the last row answers the question that matters, `P(next token | "hel")`, so the code takes `logits[-1]`. This is unrelated to whether parameters are being trained.

---

## Greedy decoding

```python
next_token_id = torch.argmax(probabilities)
```

Always selects the token with the highest probability. Same model + same context → same next token (deterministic).

## Sampling

```python
next_token_id = torch.multinomial(probabilities, num_samples=1)
```

Draws a token with chance proportional to its probability. For an illustrative distribution `A: 0.70, B: 0.20, C: 0.10`, greedy always picks `A`; sampling usually picks `A`, sometimes `B`, occasionally `C`.

`torch.manual_seed(seed)` fixes the random number stream, so each seeded generation is reproducible.

---

## Observed results

Actual output of the run:

```text
Training text: 'hello'
Input: 'hell'
Target: 'ello'

Step   0 | loss=3.282284 | prediction='sufu'
Step   1 | loss=2.150073 | prediction='elfo'
Step   2 | loss=1.244201 | prediction='ello'
Step   5 | loss=0.239875 | prediction='ello'
Step  10 | loss=0.073055 | prediction='ello'
Step  20 | loss=0.027127 | prediction='ello'
Step  50 | loss=0.008577 | prediction='ello'
Step 100 | loss=0.003794 | prediction='ello'

GREEDY:
'h'    -> 'e'  p=0.995203
'he'   -> 'l'  p=0.997644
'hel'  -> 'l'  p=0.997822
'hell' -> 'o'  p=0.994362

Final greedy generation: 'hello'

Sampling seeds 1-5:
all produced 'hello'
```

---

## Interpretation

**Argmax is correct long before training is "done".** At step 2 the argmax already spells `ello`, yet the loss keeps falling from 1.24 to 0.0038. Argmax only checks which token is largest; CrossEntropyLoss rewards the probability of the correct token, which keeps rising.

**Greedy generation reproduces the training word.** Each step chose the correct token with probability about 99.4%–99.8%.

**All five sampled generations were `hello`.** Sampling allows alternatives, but with the correct token at roughly 99.5%–99.8%, all other tokens share well under 1% combined. A random draw almost never selects them. This tiny dataset (one five-letter word, 100 steps) caused the model to strongly memorize the sequence. The experiment was deliberately not altered to force diversity; the result is honest.

---

## Limitations

- One training sequence; the model memorizes rather than generalizes.
- Because the distribution is so concentrated, this run cannot show how sampling creates variety.
- Temperature, top-k and top-p are not implemented (future concept studies).
- No KV cache: the whole context is recomputed at every step.
- Maximum context is 32 tokens (the size of the positional embedding table), and generation does not stop at an end-of-sequence token.

---

## Key takeaway

```text
Generation = repeatedly predict the next token from the current context,
use only logits[-1], choose a token (argmax or multinomial),
append it, and feed the longer context back into the model.
```

Training changes weights using known targets. Generation uses fixed weights and the model's own previous outputs.
