# =====================================================================
# Experiment 30 — Autoregressive Generation and Sampling
# =====================================================================
#
# Experiment 29 (TRAINING) -- mostly review here
# ----------------------------------------------
#   input + known target
#   -> logits
#   -> loss
#   -> backward
#   -> optimizer.step()
#   -> weights change
#
# Experiment 30 (GENERATION) -- the new part
# ------------------------------------------
#   context only (no target exists)
#   -> logits[-1]
#   -> probabilities
#   -> choose next token
#   -> append token
#   -> run model again
#
# The model architecture (sections 1-2), the training data (3) and the
# training loop (4) are REVIEW. They exist only so that we have a model
# that has learned something to generate from.
#
# What is genuinely NEW in this file (sections 5-6):
#   - autoregressive generation
#   - greedy decoding
#   - sampling
#   - feeding the generated output back in as input
#
# No weights are changed anywhere after section 4.
# =====================================================================

import torch
from torch import nn


# Fixes the random initial weights, so the training run is reproducible.
torch.manual_seed(0)


# ---------------------------------------------------------------------
# 1. Tiny character vocabulary
# ---------------------------------------------------------------------
#
# A neural network cannot read characters; it only works with numbers.
# So we keep two lookup tables:
#
#   human-readable characters   <->   integer token IDs
#        "h", "e", "l"                    9, 6, 13
#
# (Tokenization theory was covered in Experiment 13; here each
# character is simply one token.)

vocab = [
    "\n",
    " ",
    "a",
    "b",
    "c",
    "d",
    "e",
    "f",
    "g",
    "h",
    "i",
    "j",
    "k",
    "l",
    "m",
    "n",
    "o",
    "p",
    "q",
    "r",
    "s",
    "t",
    "u",
    "v",
    "w",
    "x",
    "y",
    "z",
]

# stoi = "string to integer": character -> token ID  (used by encode)
stoi = {char: index for index, char in enumerate(vocab)}

# itos = "integer to string": token ID -> character  (used by decode)
itos = {index: char for char, index in stoi.items()}

# 28 possible tokens. The model's output layer will produce
# one score for each of them.
vocab_size = len(vocab)


def encode(text: str) -> torch.Tensor:
    # "hell" -> tensor([9, 6, 13, 13])
    # Shape: (sequence_length,)   dtype: long (integer IDs, as
    # nn.Embedding requires).
    return torch.tensor([stoi[char] for char in text], dtype=torch.long)


def decode(token_ids: torch.Tensor) -> str:
    # tensor([9, 6, 13, 13]) -> "hell"
    # Only for humans: the model itself never sees characters.
    return "".join(itos[token_id.item()] for token_id in token_ids)


# ---------------------------------------------------------------------
# 2. Tiny Transformer language model  (review of Experiments 2-12)
# ---------------------------------------------------------------------
#
# Pipeline implemented below:
#
#   token IDs
#     |
#   token embeddings + positional embeddings
#     |
#   multi-head causal attention
#     |
#   residual connection + LayerNorm
#     |
#   feed-forward network
#     |
#   residual connection + LayerNorm
#     |
#   LM head
#     |
#   logits over the vocabulary


class TinyLanguageModel(nn.Module):
    def __init__(
        self,
        vocab_size: int,
        embedding_dim: int = 16,
        num_heads: int = 2,
        hidden_dim: int = 32,
    ):
        super().__init__()

        # token ID -> learned vector of size embedding_dim.
        self.token_embedding = nn.Embedding(vocab_size, embedding_dim)

        # position index (0, 1, 2, ...) -> learned vector.
        # Attention itself has no notion of order, so we add this.
        # 32 = maximum context length this model supports.
        self.position_embedding = nn.Embedding(
            32,
            embedding_dim,
        )

        # Multi-head self-attention. batch_first=True means inputs are
        # shaped (batch, sequence, embedding).
        self.attention = nn.MultiheadAttention(
            embed_dim=embedding_dim,
            num_heads=num_heads,
            batch_first=True,
        )

        self.layer_norm_1 = nn.LayerNorm(embedding_dim)

        # Applied independently to every position:
        # embedding_dim -> hidden_dim -> embedding_dim.
        self.feed_forward = nn.Sequential(
            nn.Linear(embedding_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, embedding_dim),
        )

        self.layer_norm_2 = nn.LayerNorm(embedding_dim)

        # LM head: turns each hidden vector (size embedding_dim = 16)
        # into ONE RAW SCORE PER VOCABULARY TOKEN (size vocab_size = 28).
        self.lm_head = nn.Linear(
            embedding_dim,
            vocab_size,
        )

    def forward(self, token_ids: torch.Tensor) -> torch.Tensor:
        # token_ids: (sequence_length,)   e.g. (4,) for "hell"
        sequence_length = token_ids.shape[0]

        # tensor([0, 1, 2, ..., sequence_length - 1])
        # Shape: (sequence_length,)
        positions = torch.arange(sequence_length)

        # Token embedding:      (sequence_length, embedding_dim)
        # Position embedding:   (sequence_length, embedding_dim)
        # Sum ("what" + "where"): (sequence_length, embedding_dim)
        x = (
            self.token_embedding(token_ids)
            + self.position_embedding(positions)
        )

        # Add batch dimension (the attention layer expects one):
        # (sequence, embedding)
        # ->
        # (1, sequence, embedding)
        x = x.unsqueeze(0)

        # Causal mask: shape (sequence_length, sequence_length).
        #
        # torch.ones(...) is a square of ones. torch.triu(..., diagonal=1)
        # keeps only the part strictly ABOVE the main diagonal, i.e.
        # entry [row i, column j] is 1 when j > i: "position i would be
        # looking at a LATER position j". .bool() turns that into True,
        # and True means "blocked" for MultiheadAttention.
        #
        # Example, sequence_length = 3 (True = forbidden):
        #   pos 0:  [False, True,  True ]   sees only itself
        #   pos 1:  [False, False, True ]   sees 0 and 1
        #   pos 2:  [False, False, False]   sees 0, 1 and 2
        #
        # Why it matters: when learning "he" -> "l", the representation
        # at "he" must NOT be able to look at the future "l". If it could,
        # it would simply copy the answer ("cheat") instead of learning to
        # predict it, and it would be useless at generation time, when
        # the future does not exist yet.
        causal_mask = torch.triu(
            torch.ones(sequence_length, sequence_length),
            diagonal=1,
        ).bool()

        # Self-attention: query = key = value = x.
        # attention_output: (1, sequence, embedding)
        attention_output, _ = self.attention(
            x,
            x,
            x,
            attn_mask=causal_mask,
            need_weights=False,
        )

        # Residual connection (x + ...) then LayerNorm.
        # Shape stays (1, sequence, embedding).
        x = self.layer_norm_1(
            x + attention_output
        )

        # (1, sequence, embedding) -> (1, sequence, embedding)
        feed_forward_output = self.feed_forward(x)

        # Second residual + LayerNorm. Shape unchanged.
        x = self.layer_norm_2(
            x + feed_forward_output
        )

        # LM HEAD AND LOGITS
        #
        # x is the Transformer's hidden representation:
        #   (1, sequence, embedding_dim)   -- numbers that describe
        #   each position, but are not yet tied to specific tokens.
        #
        # The LM head maps every position's vector to
        # vocab_size raw scores:
        #   (1, sequence, embedding_dim) -> (1, sequence, vocab_size)
        #
        # These scores are LOGITS. Logits are NOT probabilities: they can
        # be negative, they do not sum to 1, and a bigger logit only
        # means "more likely". To get probabilities we must later apply
        # softmax(logits) -- see CrossEntropyLoss (inside it) and the
        # generation loop (explicitly).
        #
        # EVERY position gets its own vocab-sized vector, because every
        # position is a separate "what comes next after this prefix?"
        # question. For "hell":
        #   row 0 -> scores for the token after "h"
        #   row 1 -> scores for the token after "he"
        #   row 2 -> scores for the token after "hel"
        #   row 3 -> scores for the token after "hell"
        logits = self.lm_head(x)

        # Remove batch dimension:
        # (1, sequence, vocab_size) -> (sequence, vocab_size)
        return logits.squeeze(0)


# ---------------------------------------------------------------------
# 3. Training data  (review of Experiment 14: shifted targets)
# ---------------------------------------------------------------------

text = "hello"

# The target is the input shifted ONE position to the left:
#
#   input:   h e l l      (text[:-1], drops the last character)
#   target:  e l l o      (text[1:],  drops the first character)
#
# Reading column by column gives four next-token training examples
# from a single short sequence:
#
#   "h"    -> "e"
#   "he"   -> "l"
#   "hel"  -> "l"
#   "hell" -> "o"
#
# Thanks to the causal mask, position i only sees tokens 0..i, so each
# position really is a different prefix with its own correct answer,
# and all four are learned in one forward pass.
#
# input_ids:  (4,)  token IDs of "hell"
# target_ids: (4,)  token IDs of "ello"
input_ids = encode(text[:-1])
target_ids = encode(text[1:])

print("Training text:", repr(text))
print("Input:", repr(decode(input_ids)))
print("Target:", repr(decode(target_ids)))
print()


# ---------------------------------------------------------------------
# 4. Train the model  (review of Experiment 29)
# ---------------------------------------------------------------------

model = TinyLanguageModel(vocab_size)

# Compares RAW LOGITS against the correct token IDs. It applies
# softmax internally, so we must NOT apply softmax ourselves here.
criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.SGD(
    model.parameters(),
    lr=0.2,
)


for step in range(101):
    # PyTorch ACCUMULATES gradients in .grad across backward() calls
    # unless they are cleared. Remove the previous step's gradients.
    optimizer.zero_grad()

    # Forward pass: logits (4, 28) -- one row per input position.
    logits = model(input_ids)

    # logits: (4, vocab_size) float scores
    # target_ids: (4,) correct token IDs
    # loss: scalar. Low when the correct token has high probability.
    loss = criterion(
        logits,
        target_ids,
    )

    # Compute the gradient of the loss for every parameter.
    loss.backward()

    # Use those gradients to modify the parameters (SGD, lr=0.2).
    optimizer.step()

    if step in {0, 1, 2, 5, 10, 20, 50, 100}:
        # argmax over the vocabulary dimension: the single most likely
        # token for each of the 4 positions. Shape: (4,)
        predictions = torch.argmax(
            logits,
            dim=-1,
        )

        # HOW TO READ THIS OUTPUT
        #
        # At step 2 the argmax prediction already spells 'ello'.
        # That does NOT mean training is finished.
        #
        # argmax only asks "which token has the largest score?".
        # It ignores HOW MUCH probability the correct token has.
        # CrossEntropyLoss looks at that probability, so it keeps
        # falling while the correct tokens go from, say, "barely the
        # best" to "almost certain":
        #
        #   step   2 -> loss ~1.24  (correct, but not confident)
        #   step 100 -> loss ~0.004 (correct and very confident)
        #
        # (Note: this logged loss/prediction come from the forward pass
        # BEFORE that step's optimizer.step().)
        print(
            f"Step {step:3d} | "
            f"loss={loss.item():.6f} | "
            f"prediction={repr(decode(predictions))}"
        )


# ---------------------------------------------------------------------
# 5. Greedy autoregressive generation  (NEW)
# ---------------------------------------------------------------------

print()
print("=" * 60)
print("GREEDY AUTOREGRESSIVE GENERATION")
print("=" * 60)

# Two DIFFERENT switches; do not confuse them:
#
# model.eval()
#   -> puts layers that behave differently in training vs inference
#      into evaluation mode (e.g. Dropout, BatchNorm). This model has
#      no such layers, so it changes nothing here, but it is the
#      correct habit. It does NOT disable gradients.
#
# torch.no_grad()  (used below)
#   -> stops PyTorch from building the gradient graph. We are not going
#      to call backward(), so that bookkeeping would be wasted memory
#      and time.
model.eval()

# Starting context: just "h". Shape: (1,)
generated = encode("h")

with torch.no_grad():
    # THE AUTOREGRESSIVE LOOP
    #
    #   current context
    #     -> model(context)
    #     -> logits for every context position
    #     -> logits[-1]
    #     -> softmax
    #     -> next-token distribution
    #     -> choose token
    #     -> append token
    #     -> new context
    #     -> repeat
    #
    # What happens in this run:
    #
    #   "h"    -> 'e'  ->  "he"
    #   "he"   -> 'l'  ->  "hel"
    #   "hel"  -> 'l'  ->  "hell"
    #   "hell" -> 'o'  ->  "hello"
    #
    # 4 steps because we start with 1 token and want 5 in total.
    for generation_step in range(4):
        # logits: (current_length, vocab_size)
        # One row per token already in the context.
        logits = model(generated)

        # logits[-1]
        #
        # For the context "hel" the model produced rows for the
        # prefixes:
        #     "h"    -> scores for what follows "h"
        #     "he"   -> scores for what follows "he"
        #     "hel"  -> scores for what follows "hel"
        #
        # During generation we already HAVE the whole context "hel".
        # The earlier rows answer questions whose answers we already
        # know (they are the letters we already have). We only need
        #
        #     P(next token | "hel")
        #
        # which lives in the LAST row. Hence [-1].
        #
        # This has nothing to do with whether parameters are being
        # trained: it is just choosing which row to use.
        #
        # next_token_logits: (vocab_size,)  raw scores, NOT probabilities
        next_token_logits = logits[-1]

        # softmax turns raw scores into a probability distribution:
        # all values in [0, 1] and they sum to 1.
        # probabilities: (vocab_size,)
        probabilities = torch.softmax(
            next_token_logits,
            dim=-1,
        )

        # GREEDY DECODING: always pick the token with the greatest
        # probability.
        #
        # Consequence: same model + same context
        #              -> always the same next token (deterministic).
        #
        # (Other decoding strategies such as temperature, top-k and
        # top-p exist; they are future topics.)
        #
        # next_token_id: 0-dimensional tensor (a scalar), shape ()
        next_token_id = torch.argmax(
            probabilities,
        )

        print()
        print(
            f"Context before step {generation_step + 1}: "
            f"{repr(decode(generated))}"
        )

        print(
            "Selected token:",
            repr(itos[next_token_id.item()]),
        )

        # How confident the model is in its choice (~0.995+ here).
        print(
            "Probability:",
            f"{probabilities[next_token_id].item():.6f}",
        )

        # torch.cat is what makes this loop AUTOREGRESSIVE.
        #
        # The token the model just predicted is appended to the context
        # and becomes part of the NEXT model input. The model consumes
        # its own previous outputs.
        #
        # torch.cat joins 1-D tensors, but next_token_id is a scalar,
        # so unsqueeze(0) first turns it into shape (1,).
        #   (n,) + (1,) -> (n + 1,)
        generated = torch.cat(
            [
                generated,
                next_token_id.unsqueeze(0),
            ]
        )

        print(
            "New context:",
            repr(decode(generated)),
        )


print()
print("Final greedy generation:", repr(decode(generated)))


# ---------------------------------------------------------------------
# 6. Sampling instead of argmax  (NEW)
# ---------------------------------------------------------------------
#
# Greedy always takes the top token. Sampling instead DRAWS a token at
# random, weighted by the model's probabilities.
#
# Intuition with a made-up distribution:
#
#   A: 0.70   B: 0.20   C: 0.10
#
#   greedy   -> always A
#   sampling -> usually A, sometimes B, occasionally C
#
# The loop below is identical to the greedy one except for ONE line:
# argmax is replaced by multinomial.

print()
print("=" * 60)
print("SAMPLING")
print("=" * 60)


def generate_with_sampling(
    model: nn.Module,
    initial_text: str,
    new_tokens: int,
    seed: int,
) -> str:
    # Sampling uses PyTorch's random number generator. Fixing the seed
    # makes each run reproducible: same seed -> same "random" choices.
    # Different seeds give different random streams.
    torch.manual_seed(seed)

    # (current_length,) token IDs
    generated_ids = encode(initial_text)

    with torch.no_grad():
        for _ in range(new_tokens):
            # (current_length, vocab_size)
            logits = model(generated_ids)

            # Last row only: scores for the token after the full context.
            # (vocab_size,)
            next_token_logits = logits[-1]

            # (vocab_size,) probabilities summing to 1
            probabilities = torch.softmax(
                next_token_logits,
                dim=-1,
            )

            # Draw ONE token ID with chance proportional to its
            # probability. (multinomial accepts weights, so
            # probabilities are fine as they are.)
            #
            # Result shape is (1,) -- already 1-D, which is why no
            # unsqueeze(0) is needed before torch.cat below.
            next_token_id = torch.multinomial(
                probabilities,
                num_samples=1,
            )

            # Same feedback step as in greedy decoding: the sampled
            # token becomes part of the next input.
            generated_ids = torch.cat(
                [
                    generated_ids,
                    next_token_id,
                ]
            )

    return decode(generated_ids)


for seed in range(1, 6):
    sampled_text = generate_with_sampling(
        model=model,
        initial_text="h",
        new_tokens=4,
        seed=seed,
    )

    print(
        f"Seed {seed}: {repr(sampled_text)}"
    )


# ---------------------------------------------------------------------
# WHY ALL FIVE SEEDS PRODUCED "hello"
# ---------------------------------------------------------------------
#
# Sampling ALLOWS alternatives, but the greedy run printed the
# probabilities of the chosen tokens:
#
#   'h'    -> 'e'  p=0.995203
#   'he'   -> 'l'  p=0.997644
#   'hel'  -> 'l'  p=0.997822
#   'hell' -> 'o'  p=0.994362
#
# With the correct token at ~99.5%-99.8%, all other 27 tokens together
# share only ~0.2%-0.6%. A random draw almost never lands on them, so
# every seed picks the same token at every step.
#
# This is an honest result, not a bug: a model trained for 100 steps on
# ONE five-letter word has essentially memorized it. We do not
# artificially flatten the distribution to force variety; sampling
# diversity needs a model that is genuinely uncertain.


# =====================================================================
# MENTAL MODEL
# =====================================================================
#
# TRAINING
# ========
# context + correct next tokens
#   -> logits
#   -> loss
#   -> gradients
#   -> update weights
#
# GENERATION
# ==========
# context
#   -> logits[-1]
#   -> probabilities (softmax)
#   -> choose next token (argmax = greedy, multinomial = sampling)
#   -> append (torch.cat)
#   -> repeat
# =====================================================================
