# Credential Mapping Math Model

## Scope

This is a **standalone educational model** for a Discrete Math project. It is intentionally **not** a real password storage design and should not be used to protect real credentials.

## 1. Core sets

Let:

- $$S$$ be the set of services.
- $$U$$ be the set of usernames.
- $$P$$ be the set of password labels or password values used in the demo.

Define the account-key set:

$$A \subseteq S \times U$$

Each element of $$A$$ is an ordered pair $$a = (s, u)$$ where $$s \in S$$ and $$u \in U$$.

Interpretation: an account is identified by the pair $$(\text{service}, \text{username})$$.

## 2. Credential mapping as a function

Define the credential mapping:

$$f : A \to P$$

with

$$f(s, u) = p$$

meaning that the account $$(s, u)$$ is assigned password $$p$$.

For $$f$$ to be a well-defined function, every account key in $$A$$ must map to **exactly one** password in $$P$$.

So the model allows:

- one password per account key

and disallows:

- two different passwords assigned simultaneously to the same exact $$(\text{service}, \text{username})$$ pair

## 3. Equality of account keys

Two account keys are equal exactly when both coordinates match:

$$(s_1, u_1) = (s_2, u_2) \iff s_1 = s_2 \text{ and } u_1 = u_2$$

This means:

- same username on different services gives different account keys
- different usernames on the same service gives different account keys

Examples:

- $$(\text{GitHub}, \text{alice}) \neq (\text{Gmail}, \text{alice})$$
- $$(\text{Canvas}, \text{alice}) \neq (\text{Canvas}, \text{alice2})$$

## 4. Range (image)

The **range** or **image** of $$f$$ on the stored-account set $$A$$ is:

$$f(A) = \{f(a) : a \in A\} \subseteq P$$

Equivalently,

$$f(A) = \{p \in P : \exists a \in A \text{ such that } f(a)=p\}$$

Interpretation: $$f(A)$$ is the set of passwords that are actually used by at least one stored account.

For a finite credential set, injectivity can be checked by comparing the size of the domain to the size of the image:

$$f \text{ is injective } \iff |f(A)| = |A|$$

## 5. Injectivity and password reuse

The function $$f$$ is **injective** (one-to-one) if:

$$f(a_1) = f(a_2) \implies a_1 = a_2$$

Equivalently, in account-key notation:

$$f(s_1, u_1) = f(s_2, u_2) \implies (s_1, u_1) = (s_2, u_2)$$

Interpretation for the demo:

- if $$f$$ is injective, no two different accounts share the same password
- if $$f$$ is **not** injective, then at least one password is reused across multiple accounts

A password $$p \in P$$ is reused exactly when its preimage contains more than one account:

$$|f^{-1}(\{p\})| > 1$$

## 6. Preimages and inverse functions

For any password $$p \in P$$, define its preimage set:

$$f^{-1}(\{p\}) = \{a \in A : f(a) = p\}$$

or equivalently:

$$f^{-1}(\{p\}) = \{(s,u) \in A : f(s,u) = p\}$$

Interpretation:

- if password $$p$$ is exposed, then every account in $$f^{-1}(\{p\})$$ is potentially exposed
- if $$|f^{-1}(\{p\})| = 0$$, the password is not currently used in the model
- if $$|f^{-1}(\{p\})| = 1$$, exactly one account uses it
- if $$|f^{-1}(\{p\})| > 1$$, the breach propagates to every account in that set

A true inverse function is different from a preimage set.

A genuine inverse function exists only when $$f$$ is injective. In that case we can define:

$$f^{-1} : f(A) \to A$$

by the rule

$$f^{-1}(p) = a \iff f(a)=p$$

This works only when each password in $$f(A)$$ comes from exactly one account.

If $$f$$ is **not** injective, then a true inverse function does **not** exist, because one password value may correspond to multiple account keys. However, the preimage notation $$f^{-1}(\{p\})$$ still makes sense for every password, injective or not.

## 7. Small concrete example

Let:

$$A = \{
(\text{Gmail}, \text{alice}),
(\text{GitHub}, \text{alice}),
(\text{Canvas}, \text{alice}),
(\text{Bank}, \text{alice})
\}$$

Suppose:

- $$f(\text{Gmail}, \text{alice}) = p_1$$
- $$f(\text{GitHub}, \text{alice}) = p_2$$
- $$f(\text{Canvas}, \text{alice}) = p_1$$
- $$f(\text{Bank}, \text{alice}) = p_3$$

Then:

- $$f(A) = \{p_1, p_2, p_3\}$$
- $$|A| = 4$$ and $$|f(A)| = 3$$, so $$f$$ is not injective
- $$f^{-1}(\{p_1\}) = \{(\text{Gmail}, \text{alice}), (\text{Canvas}, \text{alice})\}$$
- $$f^{-1}(\{p_2\}) = \{(\text{GitHub}, \text{alice})\}$$
- $$f^{-1}(\{p_3\}) = \{(\text{Bank}, \text{alice})\}$$

Because two accounts map to $$p_1$$, a true inverse function $$f^{-1}: f(A) \to A$$ does not exist for this example.

## 8. Translation to simple data structures

Represent $$f$$ as a direct map from account keys to passwords.

### Direct map

- key: $$(\text{service}, \text{username})$$
- value: password label/value

```text
credentials = {
  ("Gmail",  "alice"): "p1",
  ("GitHub", "alice"): "p2",
  ("Canvas", "alice"): "p1",
  ("Bank",   "alice"): "p3"
}
```

This is the most direct implementation of the function $$f : A \to P$$.

### Reverse index

To compute preimages efficiently, also maintain a reverse map from passwords to the set of accounts using them.

- key: password
- value: set of account keys

```text
password_to_accounts = {
  "p1": {("Gmail", "alice"), ("Canvas", "alice")},
  "p2": {("GitHub", "alice")},
  "p3": {("Bank", "alice")}
}
```

This structure directly models the preimage sets:

$$password\_to\_accounts[p] = f^{-1}(\{p\})$$

## 9. Minimal operations to support the math

For the educational demo, the core operations are:

1. **Add or update an account mapping**
   - input: $$(\text{service}, \text{username}, \text{password})$$
   - effect: define or redefine $$f(s,u)$$

2. **Lookup password for an account**
   - input: $$(\text{service}, \text{username})$$
   - output: $$f(s,u)$$ if defined

3. **Check injectivity / detect reuse**
   - test whether any preimage has size greater than 1
   - for finite $$A$$, equivalently compare $$|f(A)|$$ with $$|A|$$

4. **List reused passwords**
   - output: all passwords $$p$$ such that $$|f^{-1}(\{p\})| > 1$$

5. **Get preimage of a breached password**
   - input: password $$p$$
   - output: the set $$f^{-1}(\{p\})$$

## 10. Verifiable invariants

A good demo can check these conditions after each operation:

1. **Function invariant**
   - every account key appears at most once in the direct map

2. **Reverse-index consistency**
   - $$a \in password\_to\_accounts[p]$$ if and only if $$f(a) = p$$

3. **Injectivity condition**
   - $$f$$ is injective if and only if every reverse-map set has size at most 1
   - for finite $$A$$, equivalently $$|f(A)| = |A|$$

4. **Breach tracing condition**
   - exposed accounts for password $$p$$ are exactly the reverse-map set for $$p$$

## 11. Clean terminology to use in the project

- **Domain**: the set of stored account keys $$A \subseteq S \times U$$
- **Codomain**: the set of password values/labels $$P$$
- **Range / image**: the subset $$f(A) \subseteq P$$ of passwords actually used
- **Function**: $$f : A \to P$$
- **Injective**: no password reuse across distinct account keys
- **Inverse function**: exists only when $$f$$ is injective
- **Preimage of a password**: all account keys mapped to that password
- **Not injective**: at least one reused password exists

## 12. Stage 1 implementation target

The first Python stage should implement only the mathematical core:

- direct map for $$f$$
- reverse index for preimages
- add/update operation
- lookup operation
- injectivity check
- reused-password reporting
- breached-password preimage lookup

No UI is needed for this stage.
