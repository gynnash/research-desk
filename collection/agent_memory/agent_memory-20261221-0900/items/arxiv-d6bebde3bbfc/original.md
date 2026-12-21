---
schema_version: 1
kind: original_snapshot
title: 'Forget the Lineage: Forward-Secure, Lineage-Complete Cryptographic Erasure
  for LLM-Agent Memory'
source_id: paper-3eb66507-5264-41b5-bee1-e6db9b801a34
source: arXiv
authors:
- Ameur, Yulliwas
- Mokhtari, Billal
- Bouzefrane, Samia
published_at: '2026-11-13'
source_version: v1
topics:
- agent_memory
source_url: https://arxiv.org/abs/2611.18133v1
captured_at: '2026-12-21T07:16:06.354215+00:00'
content_sha256: 43bcc60a765450eb849fc12683b6b6fa8e69ffe107a9cbd1df2b8635dc8df232
coverage: full_text
research_coverage: full_text
---

# Forget the Lineage: Forward-Secure, Lineage-Complete Cryptographic Erasure for LLM-Agent Memory

> 原文抽取归档，用于阅读及重放，内容不代表已核实的研究结论。

- [打开来源原文](https://arxiv.org/abs/2611.18133v1)。
- 原文归档保存完整可用抽取文本；绑定的模型材料范围为 `full_text`，可小于本归档。
- 归档自身不表示已经执行研究或审阅；实际执行与审阅状态以对应研究回执为准。
- 不保存可执行网页、PDF 版式或图片，不保证公式和图表的抽取完整性，未复现实验。
- 抽取方式：`html`；抽取范围：`full_text`。
- 抽取限制：Text extraction does not verify figures, layout, or faithful mathematical rendering.
- 取材：html / success / extracted。

## 获取记录

- [text/html](https://arxiv.org/abs/2611.18133v1)；响应 SHA-256：`b1233289b5d89803b063c633c67c87d1bd35d29c0bc6df329e01369c5b2db96c`；抓取时间：2026-12-21T07:15:35.200877+00:00。
- [text/html](https://arxiv.org/html/2611.18133v1)；响应 SHA-256：`3df4ebb05e5a778d2f7c3617d52b236ba120d329ee9a48e38b59b3da2d7584df`；抓取时间：2026-12-21T07:15:43.447396+00:00。

## 抽取正文

### S1 · Forget the Lineage: Forward-Secure, Lineage-Complete Cryptographic Erasure for LLM-Agent Memory

[原文定位](https://arxiv.org/html/2611.18133v1)

Yulliwas Ameur

Email: yulliwas.ameur@efrei.fr

Corresponding author: Corresponding author.

Affiliation: Efrei Research Lab, Université Paris-Panthéon-Assas, 30–32 avenue de la République, 94800, Villejuif, France

Affiliation: Cédric laboratory, Conservatoire national des arts et métiers (Cnam), 292 rue Saint-Martin, 75003, Paris, France

Billal Mokhtari

Affiliation: Cédric laboratory, Conservatoire national des arts et métiers (Cnam), 292 rue Saint-Martin, 75003, Paris, France

Samia Bouzefrane

Affiliation: Cédric laboratory, Conservatoire national des arts et métiers (Cnam), 292 rue Saint-Martin, 75003, Paris, France

### S2 · Abstract

[原文定位](https://arxiv.org/html/2611.18133v1#abstract1)

Large language model (LLM) agents keep a long-term memory that the model itself writes: summaries, extracted facts and embeddings derived

from what users said. Deleting a message is therefore not enough: its derivatives, storage residue

and backups survive. We define lineage-complete forward-secure erasure: after a forget

request, an adversary that later obtains all storage and the agent’s current keys learns nothing about the

forgotten input or any memory derived from it. We present LinEra, which encrypts each memory under a key derived

from its parents’ keys along the derivation graph; source keys come from a puncturable pseudorandom function, so forgetting is a

single puncture and every descendant becomes unreadable without being located. A sound lineage rule records

as parents everything the writer saw, which confines all influence of a source to its descendants. We prove

security and lineage integrity and integrate LinEra with mem0. With real LLMs from two families (1.5B to 7B

parameters) writing the memory of LoCoMo conversations, an attacker holding every file and the current keys

recovers, on all ten conversations written by the largest model, 70 of

71 forgotten secrets after logical deletion, 67 with per-object or

epoch keys, and none with LinEra; the same holds for every writer tested. The price is a larger forgetting radius,

which follows a simple law in the writer’s fan-in: forgetting 1% of turns erases 73.0%

of derived memories with session-level summaries but only 3.8% with four-turn windows,

which also answer better; re-deriving restores what is lost.

### S3 · Keywords:

[原文定位](https://arxiv.org/html/2611.18133v1)

LLM agents , secure deletion , cryptographic erasure , puncturable pseudorandom functions , forward security , data lineage , right to erasure

### S4 · 1 Introduction

[原文定位](https://arxiv.org/html/2611.18133v1#S1)

Large language model (LLM) agents now keep a long-term memory of their users. Memory layers such

as mem0 [1] turn conversations into facts and summaries, store them with their embeddings, and

bring them back into later prompts. This memory is personal data, and users can ask to have it erased

[2]. Erasure is harder than it looks, because most of the memory was not written by the user: it was

written by the model, from what the user said.

Example. Alice tells her assistant that her new door code is 74200. That evening the agent writes a

summary of the day and a fact “Alice’s door code is 74200”. A week later it writes a profile entry from that

summary. When Alice asks the agent to forget her message, deleting the message is not enough: the fact, the summary

and the profile entry still hold the code, and so may the free pages of the database, the vector index and last

night’s backup. In our experiments, the 1.5-billion-parameter model that wrote the memory copied the exact secret

into a derived memory for 14 of 35 planted secrets, and its topic for

22 of them.

This paper asks a precise question: after a forget request, can we guarantee that the forgotten input and

everything derived from it are unreadable, for good, even for someone who later steals the whole storage and the

system’s current keys? Existing answers fall short. Logical deletion across memory layers

[3] trusts the store after the fact. Replaying the agent without the input

[4] is costly and leaves storage residue. Cryptographic erasure with one key per object, as

in Holepunch [5], or one key per epoch, as proposed against soft-deleted vectors

[6], erases the targeted object but not the memories that the model derived from it.

### S5 · Our approach

[原文定位](https://arxiv.org/html/2611.18133v1#S1.SS0.SSS0.Px1)

We make the key of every memory depend on the keys of the memories it was derived from. Source keys come from a

puncturable pseudorandom function (PPRF) [7, 8]; the key of a derived memory is an

HKDF of its parents’ keys. Forgetting a source is a single puncture of the PPRF. Every descendant then

becomes undecryptable at once, wherever its ciphertext lives, without being located. To know the parents, we use a

sound lineage rule: the parents of a memory are everything the model saw when it wrote it. This rule needs

no access to the model, only to the prompt, and it is what makes the cryptographic guarantee meaningful

(Lemma 1).

### S6 · Findings

[原文定位](https://arxiv.org/html/2611.18133v1#S1.SS0.SSS0.Px2)

On 128 LoCoMo sessions whose memory was written by a real model, an attacker holding every file and

the current keys recovers 35 of 35 forgotten secrets after logical

deletion, 22 after per-object or epoch keys, and none after LinEra with the sound rule.

The guarantee has a price, and we measure it precisely: a memory written from f source turns survives a random

forget rate p with probability close to (1-p)^{f} . A typical session-level writer that also reads earlier

summaries has a fan-in of more than a hundred turns, so forgetting 1% of the turns erases 74.8%

of the derived memories. The remedy is to keep the writer’s context small: when the same model extracts facts from four-turn windows,

the radius at 1% falls to 3.9% (against

64.4% for the session writer on the same conversations), and answer

quality is not hurt. Re-deriving the lost memories from what survives restores answer quality in both settings, at the cost of one

model call per affected session or window. A larger writer, Qwen2.5-7B, on all ten LoCoMo conversations confirms

each of these findings: 67 of 71 forgotten secrets leak with

per-object keys and none with LinEra, and the radius at 1% is 73.0% for the session writer

(predicted 77.2%) and 3.8% for four-turn windows.

### S7 · Contributions

[原文定位](https://arxiv.org/html/2611.18133v1#S1.SS0.SSS0.Px3)

1.

A security definition, LC-FS, for lineage-complete forward-secure erasure in agent memory, and a lemma that

connects it to what an LLM writer can have seen (Section 4).

2.

LinEra, a key graph over a GGM puncturable PRF with an encrypted vector index whose shard keys follow the

lineage, crash-consistent state and compaction, and a 140-line integration into mem0 (Section 5).

3.

Proofs of LC-FS security in the random-oracle model and, with a polynomial loss, in the standard model, and of lineage integrity (Section 6, Appendices A and B).

4.

An evaluation with real LLM writers from two model families and three sizes (1.5B to 7B parameters) on LoCoMo

and LongMemEval: four leakage channels,

the fan-in law of the forgetting radius (checked for writer contexts from 2 turns to whole sessions), its utility

cost and two remedies (re-derivation and small-context writing), system costs up to 10^{6} objects, and a case study

on mem0 (Section 8).

### S8 · 2 Background: How Agent Memories Grow

[原文定位](https://arxiv.org/html/2611.18133v1#S2)

Long-term memory layers for LLM agents, such as mem0 [1], follow the same loop. New messages

arrive. The framework retrieves related memories by embedding search and shows them, together with the new

messages and a short window of recent ones, to a language model. The model writes new memories: extracted facts

(“Alice moved to Lyon”), updates of older facts, or session summaries. Each memory is embedded and indexed. Later

retrievals bring these memories back into new prompts, so memories are written from memories.

Two consequences matter for erasure. First, most of what the store holds was written by the model, not

received from the user. In our LoCoMo run, the writer produced 967 derived memories from

2,795 turns. Second, information moves between objects in ways that the store does not see: a fact can

paraphrase a message, and a summary can carry a detail from an older summary. Deleting the message that a user

points at leaves these copies in place. Storage adds a third layer of copies: deleted rows stay in free database

pages, soft-deleted vectors stay in index files [6], and backups keep everything. As

we found when reading its code, mem0 2.2.1 even writes the old text of a deleted memory into its history table.

### S9 · Puncturable primitives and forward security

[原文定位](https://arxiv.org/html/2611.18133v1#S3.SS0.SSS0.Px1)

Puncturable PRFs were introduced as constrained PRFs [7, 9, 10],

with GGM [8] as the basic instance and adaptive security studied in [11].

Puncturable encryption gives forward secrecy to asynchronous messaging [12] and to 0-RTT

key exchange through Bloom-filter encryption [13] and session resumption [14].

Puncturable key wrapping [15] punctures a key-encryption key over a fixed set of tags. All of

these treat the protected items as independent. Our contribution is to make the key of an item depend on the keys

of the items it was derived from, so that one puncture erases a closure that is not known in advance.

### S10 · Secure and cryptographic deletion

[原文定位](https://arxiv.org/html/2611.18133v1#S3.SS0.SSS0.Px2)

Reardon et al. survey secure deletion [16]; cryptographic erasure (delete the key, not the data)

is the standard answer when storage cannot be overwritten. Holepunch [5] deletes files with

a GGM PPRF and crash-consistent state, and we reuse its state-handling ideas. Cloud schemes provide fine-grained

erasure in outsourced storage [17] and erasable, portable storage with oblivious key management

[18]. None of them models data that is derived from deleted data by a third process, here a

language model.

### S11 · Forgetting in LLM agents

[原文定位](https://arxiv.org/html/2611.18133v1#S3.SS0.SSS0.Px3)

Machine unlearning removes the influence of training data from model weights [19]; it is

complementary to our work, which concerns external memory. For agents, ForgetAgent [3]

deletes logically across the layers of a multi-layer memory and issues deletion receipts; execution-state unlearning

[4] replays an agent’s execution without the forgotten input; benchmark studies [20] and behavioural analyses [21, 22] show that deleted

memories keep influencing later answers. Ghost Vectors [6] shows that soft-deleted

vectors in HNSW indexes can be reconstructed and proposes per-epoch encryption. MemLineage [23]

records a signed derivation DAG to fight memory poisoning, i.e., for integrity rather than erasure. MemoRepair

[24] and agentic unlearning [25] withdraw or invalidate the memories

derived from a deleted source, logically and without a guarantee against a later theft of the storage, and a recent

benchmark [26] finds that current memory systems rarely complete a forget request end to end. These works

either rely on the store behaving honestly after deletion, or erase only the targeted object. LinEra is, to our

knowledge, the first scheme with a formal guarantee that covers derived memories and holds against a later theft of

the storage and of the current secret state.

### S12 · Revocation in agent memory

[原文定位](https://arxiv.org/html/2611.18133v1#S3.SS0.SSS0.Px4)

In earlier work with colleagues [27] we bounded the work needed to repair an agent memory

when a source is found to be wrong (an integrity and availability question) using the same dependency graph.

LinEra addresses the confidentiality side: once a source must be forgotten, how to make it and all its

derivatives unreadable for good. The two can share the lineage capture of Section 5.

### S13 · 4.1 Memory objects and their lineage

[原文定位](https://arxiv.org/html/2611.18133v1#S4.SS1)

An agent memory is a set of objects. A source object is an input that the agent received: a user

message, a tool result, a document chunk. A derived object is text or a vector that the agent itself wrote

from other objects: a session summary, an extracted fact, a merged profile entry, a note, an embedding.

Each object o has a public random tag t_{o}\in\mathcal{T}=\{0,1\}^{n} ( n=32 in our implementation) and a set of

parents P(o) of earlier objects. Sources have no parents. The parent relation forms a directed acyclic graph

(DAG), which we call the lineage graph. We write \mathsf{Anc}(o) for the ancestors of o and, for a set

\Phi of objects, \mathsf{Cl}(\Phi)=\Phi\cup\{o:\mathsf{Anc}(o)\cap\Phi\neq\emptyset\} for its lineage closure:

\Phi and everything derived from it, directly or not.

Example. On Monday Alice tells the agent “my new door code is 74200” (source s ). That evening the agent

writes a summary r of the day (parents: all Monday messages) and a fact f “Alice has a new door code”

(same parents). On Tuesday it retrieves r to write a weekly profile w . Then \mathsf{Cl}(\{s\})=\{s,r,f,w\} .

### S14 · 4.2 Which parents? The lineage rule

[原文定位](https://arxiv.org/html/2611.18133v1#S4.SS2)

The lineage graph is not given; the memory pipeline must record it. A lineage rule decides P(d) when a

derived object d is written. We study two rules.

1.

Sound rule. P(d) is every object whose plaintext is in the writer’s context when d is written:

the new messages, the conversation window that the framework shows, and every memory returned by retrieval.

2.

Attributed rule. P(d) is a subset chosen by an attribution function; in our experiments, the

three context objects whose embeddings are closest to d .

The sound rule needs no knowledge of the model. It only observes what enters the prompt. Its justification is

the following simple lemma, which is the bridge between information flow and cryptography.

### S15 · Lemma 1 (Context confinement) .

[原文定位](https://arxiv.org/html/2611.18133v1#Thmlemma1)

Model the writer as a function W(\mathit{ctx},\theta,\omega) of its context, its weights \theta and its

randomness \omega . Let the sources be independent random variables and record lineage with the sound rule.

Then, for every source s , the joint content of all objects outside \mathsf{Cl}(\{s\}) is a function of the other

sources, \theta and the writer randomness; hence it is independent of the content of s .

### S16 · Proof.

[原文定位](https://arxiv.org/html/2611.18133v1#S4.SS2.2)

By induction in creation order. A source o\neq s is independent of s by assumption. A derived d\notin\mathsf{Cl}(\{s\})

has no parent in \mathsf{Cl}(\{s\}) , since otherwise d would be in the closure. By the sound rule its context is

exactly the content of its parents, which by induction does not depend on s ; so neither does d=W(\cdot) .

∎

The lemma is the reason why the sound rule is “sound”: whatever a forgotten source could have influenced is

inside its closure. It also states the three limits that no storage scheme can remove: what the weights \theta

already know, information about s that other sources also carry (if Alice repeats her code in another message,

forgetting one message does not forget the code), and anything that was copied out of the system before the

request. The attributed rule gives no such guarantee: a fact can copy a detail from a context object that the

attribution function did not select.

### S17 · 4.3 Adversary

[原文定位](https://arxiv.org/html/2611.18133v1#S4.SS3)

The adversary sees the storage at all times: ciphertexts, the lineage graph, files, backups, free pages and

logs. This captures an honest-but-curious cloud host or a backup operator. It does not see the secret

state S of the store before the forget requests. At some later time it corrupts the system and obtains

everything: all storage ever written and the current secret state. This captures a stolen laptop, a

seized server, a compelled disclosure or a compromised operator after the erasure request. The goal is that

nothing about forgotten objects and their descendants can be learned from this view. RAM content at the very

moment of forgetting, side channels on the running process and the model weights are out of scope.

### S18 · Definition 1 (LC-FS security) .

[原文定位](https://arxiv.org/html/2611.18133v1#Thmdefinition1)

Let \Pi=(\mathsf{Setup},\mathsf{Put},\mathsf{Forget}) be a memory store. The game

\mathbf{G}^{\mathrm{lcfs}}_{\Pi}(\mathcal{A}) runs as follows.

1.

The challenger runs S\leftarrow\mathsf{Setup}(1^{\lambda}) and draws b\leftarrow\{0,1\} . The public view

\Sigma (all ciphertexts ever written, including overwritten and deleted ones, and the lineage graph) starts empty.

2.

\mathcal{A} adaptively calls three oracles and always receives the new part of \Sigma :

(a)

\textsc{New}(P,m) : stores content m as a new object with parents P (existing objects) and returns its tag;

(b)

\textsc{Chal}(P,m_{0},m_{1}) , with |m_{0}|=|m_{1}| : stores m_{b} as a new object with parents P ; the object is

marked as a challenge object;

(c)

\textsc{Forget}(t) : runs \mathsf{Forget}(S,t) and adds t to \Phi .

3.

\mathcal{A} calls Corrupt and receives the current state S . It outputs b^{\prime} .

\mathcal{A} is valid if every challenge object is in \mathsf{Cl}(\Phi) at corruption time. Its advantage is

\mathrm{Adv}^{\mathrm{lcfs}}_{\Pi}(\mathcal{A})=|2\Pr[b^{\prime}=b]-1| . \Pi is lineage-complete forward-secure

(LC-FS) if this advantage is negligible for every efficient valid \mathcal{A} .

Three design choices of the definition deserve a word. First, the adversary chooses the contents and parents of

all objects, so the definition covers any writer, honest or adversarial. Second, several challenge objects are

allowed, anywhere in the closure. This models a summary of a forgotten message, a fact extracted from that

summary, and so on: by Lemma 1 these are exactly the objects whose content may depend on the

forgotten source, and the game lets them depend on the bit b . Third, the adversary gets every ciphertext ever

written, so backups and storage residue are included by construction. Note that a store which deletes rows but

keeps keys (logical deletion), or that erases only the forgotten object (per-object keys), is trivially broken:

the adversary forgets a source and wins with a challenge child.

### S19 · 5.1 Building block: a puncturable PRF

[原文定位](https://arxiv.org/html/2611.18133v1#S5.SS1)

A puncturable pseudorandom function (PPRF) [7, 9, 10]

is a PRF F(K,\cdot) with an extra operation \mathsf{Puncture}(K,x) . It returns a new key K_{\{x\}} that still

computes F(K,y) for every y\neq x , but reveals nothing about F(K,x) . We use the classic tree construction of

Goldreich, Goldwasser and Micali (GGM) [8] on n -bit inputs, with the length-doubling generator

G(s)=(G_{0}(s),G_{1}(s)) , G_{b}(s)=\mathrm{SHA\text{-}256}(b\|s) . The key is a set of tree nodes (prefix, seed) that

together cover all non-punctured inputs; initially it is the root. To evaluate x , one walks down from the node

that covers x . To puncture x , one removes that node and keeps the siblings of the path to x : at most n

new nodes. Holepunch [5] uses the same tool to delete files from a disk; we use it as the

root of a key graph.

Figure 1: LinEra in one example. Keys flow along the lineage (grey arrows). Forgetting s_{1} punctures the PPRF at

t_{s_{1}} : k_{s_{1}} can no longer be computed, so neither can the keys of its descendants r and f , even by an

attacker who later steals the store and the current key S . s_{2} and g stay readable.

### S20 · 5.2 Key derivation along the lineage graph

[原文定位](https://arxiv.org/html/2611.18133v1#S5.SS2)

The secret state is a PPRF key S . Every object o has a key

\displaystyle k_{o}

\displaystyle=F(S,t_{o})

\displaystyle\text{if }P(o)=\emptyset,

(1)

\displaystyle k_{o}

\displaystyle=\mathrm{HKDF}\big(k_{p_{1}}\|\cdots\|k_{p_{m}}\|F(S,t_{o});\ I_{o}\big)

\displaystyle\text{otherwise,}

where I_{o}=\texttt{"lf/lineage"}\|t_{o} , p_{1}<\dots<p_{m} are the parents sorted by tag, and HKDF is used with an empty salt [28, 29].

The content m of o is stored as c_{o}=\mathrm{AEAD}_{k_{o}}(m;\ \mathrm{AD}=t_{o}\|t_{p_{1}}\|\cdots\|t_{p_{m}}) with

ChaCha20-Poly1305 and a random nonce [30, 31]. The tags and the parent lists are stored in

clear next to the ciphertext. Two properties follow at once.

1.

One puncture erases a whole closure. To compute k_{d} one needs the keys of all parents, hence, by

induction, F(S,t_{a}) for every ancestor a . After \mathsf{Puncture}(S,t_{s}) , no descendant of s can be decrypted,

and the store never has to find them.

2.

Every object can be forgotten alone. The term F(S,t_{o}) in the derived case gives each derived

object its own puncture point. Forgetting a wrong fact punctures the fact and its descendants only.

Including the parents in the associated data binds each ciphertext to its lineage: a storage attacker who rewires

P(d) makes decryption fail (integrity, Section 6).

Algorithm 1 LinEra operations (state S , store \Sigma , key cache C ).

1:

procedure Put( m,P )

2:

t\leftarrow fresh random tag; record (t,P)

3:

k\leftarrow Key( t ); c\leftarrow\mathrm{AEAD}_{k}(m;\ t\|\mathrm{sort}(P)) ; append (t,P,c) to \Sigma

4:

return t

5:

procedure Key( t ) \triangleright memoised in C

6:

y\leftarrow F(S,t) \triangleright fails if t was punctured

7:

if P(t)=\emptyset then return y

8:

return \mathrm{HKDF}(k_{p_{1}}\|\cdots\|k_{p_{m}}\|y;\ I_{t}) \triangleright k_{p}= Key( p )

9:

procedure Forget( t )

10:

D\leftarrow\{t\}\cup\mathrm{desc}(t) ; decrypt the vector shards that contain D

11:

S\leftarrow\mathsf{Puncture}(S,t) ; write S atomically (temp file, fsync, rename)

12:

drop C[u] for u\in D ; rebuild the shards without D (new version)

13:

delete the rows of D \triangleright optional; security does not rely on it

14:

procedure Rotate \triangleright compaction

15:

S^{\prime}\leftarrow fresh PPRF key; re-encrypt every readable object under the keys derived from S^{\prime} ; S\leftarrow S^{\prime}

### S21 · 5.3 Forgetting, crash consistency and compaction

[原文定位](https://arxiv.org/html/2611.18133v1#S5.SS3)

Algorithm 1 summarises the operations. A forget request is durable as soon as the new state is on disk; we write it

with the usual temporary-file, fsync, rename sequence, so a crash leaves either the old or the new state.

Deleting rows afterwards is only hygiene. Each puncture adds at most n nodes of 40 bytes to S . Rotate

re-encrypts the survivors under a fresh PPRF key and brings S back to one node; it can run in the background,

like the compaction of Holepunch [5].

### S22 · 5.4 An encrypted vector index whose keys follow the lineage

[原文定位](https://arxiv.org/html/2611.18133v1#S5.SS4)

Agent memories are found by embedding search. Embeddings are themselves derived data: text can be largely

recovered from them [32], and soft-deleted vectors survive in popular index files

[6]. LinEra therefore keeps vectors in shards of at most B objects (we use

B=64 in the agent experiments and B=256 for scaling). A shard with members M and version v is one AEAD

ciphertext under

k_{\text{shard}}=\mathrm{HKDF}\big(\|_{u\in\mathrm{sort}(M)}k_{u};\ \texttt{"lf/shard"}\|\mathit{sid}\|v\big).

A shard can be decrypted only while all its members are readable. When a forget request hits a member, the

shard is decrypted first, the PPRF is punctured, and the shard is rebuilt without the closure under version

v+1 . Old copies of the shard, in backups or free pages, die with the punctured key. Search decrypts and caches

the shards in RAM and scans them; an approximate graph index [33] can be built per shard inside the

same envelope. If the process crashes between the puncture and the rebuild, the surviving members are simply

re-embedded from their (still readable) text.

### S23 · 5.5 Capturing lineage in a real memory framework

[原文定位](https://arxiv.org/html/2611.18133v1#S5.SS5)

The sound rule needs one hook: the store must know what the writer sees. We implemented it for mem0

[1] (version 2.2.1), an open-source memory layer, in about 140 lines. The

LinEra vector store implements mem0’s storage interface. A thin wrapper stores each incoming message as a source

object and opens a lineage context. During the call, every memory that mem0 retrieves through the store’s

search or get is added to the context; every memory that mem0 then inserts or updates receives

the context as parents. The context also contains the earlier messages that mem0 shows the model (its last ten

messages) when, and only when, the model is called. We found that mem0 keeps a second, plaintext SQLite database

of raw messages and of the history of each memory; its delete operation even writes the old text of the

deleted memory into it. The wrapper therefore keeps that history in RAM only.

### S24 · 5.6 Two ways to pay less for the guarantee

[原文定位](https://arxiv.org/html/2611.18133v1#S5.SS6)

The sound rule erases more than what logical deletion erases: it also erases memories that merely saw the

forgotten source. Section 8 measures this forgetting radius. We propose two remedies that keep the

guarantee.

1.

Re-derivation. After a forget request, every session that lost derived memories is summarised again

by the same writer, from its surviving sources and surviving memories. The new memories get sound parents.

The cost is one model call per affected session.

2.

Small-context writing. The radius grows with the number of source turns that the writer sees,

directly or through retrieved summaries. Writing memories from short windows of a few turns, without feeding

earlier summaries back into the writer, keeps every memory’s parent set small, so a forgotten source reaches

only the few memories written from its window.

### S25 · 6 Security Analysis

[原文定位](https://arxiv.org/html/2611.18133v1#S6)

We model G_{0},G_{1} (SHA-256 with a one-byte prefix) and HKDF as independent random oracles [34]

and the AEAD as one-time IND-CPA secure. Let \lambda=256 be the seed and key length.

### S26 · Theorem 1 ( LinEra is LC-FS secure) .

[原文定位](https://arxiv.org/html/2611.18133v1#Thmtheorem1)

Let \mathcal{A} be a valid adversary that makes q_{G} queries to G and q_{H} queries to HKDF, forgets a set

\Phi of objects, and causes N_{K} keys (object keys and shard keys) to be derived. Let C be the number of

ciphertexts in \Sigma that encrypt challenge content (challenge objects and the shard versions that contain

their vectors). Then there is an adversary \mathcal{B} , running in about the time of \mathcal{A} , such that

\mathrm{Adv}^{\mathrm{lcfs}}_{\textsc{LinEra}}(\mathcal{A})\ \leq\ \frac{2\,q_{G}\,|\Phi|\,(n+1)+2\,q_{H}\,N_{K}}{2^{\lambda}}\\

+\ 2C\cdot\mathrm{Adv}^{\mathrm{ot\text{-}ind}}_{\mathrm{AEAD}}(\mathcal{B}).

Proof idea (full proof in Appendix A). Three game hops. (i) After puncturing, the GGM nodes on

the paths to the punctured tags are never revealed; in the random-oracle model their values, and so the leaf values

F(S,t) for t\in\Phi , look uniform unless \mathcal{A} queries the oracle on one of at most |\Phi|(n+1) hidden

256-bit seeds. (ii) Every key in the closure is then an HKDF output on an input that contains at least one uniform,

hidden 256-bit block: its own punctured leaf, or the key of a parent in the closure. By induction along the DAG,

all these keys look uniform. Shard keys are handled the same way, since a shard that contains a closure member

mixes that member’s key. (iii) Each challenge ciphertext is then produced under a fresh uniform key used once, and

one-time IND-CPA security of the AEAD hides b . With q_{G}=q_{H}=2^{64} , |\Phi|=N_{K}=2^{30} and n=32 , the

first term is below 2^{-155} .

### S27 · Remark 1 (Standard model) .

[原文定位](https://arxiv.org/html/2611.18133v1#Thmremark1)

The random oracles can be removed. Appendix B proves LC-FS from the PRG security of G , a

block-keyed PRF assumption on HKDF (a dual-PRF-style property of HMAC [35, 28])

and one-time IND-CPA of the AEAD, with key separation between encryption and derivation. GGM is only selectively

secure [7, 10, 9], and our adversary chooses which

objects to forget adaptively; we avoid the exponential cost of guessing all punctured points

[11] by guessing only one forgotten ancestor of each challenge object, so the loss is

polynomial (a factor C^{\prime}N\ell , Theorem 3).

### S28 · Theorem 2 (Lineage integrity) .

[原文定位](https://arxiv.org/html/2611.18133v1#Thmtheorem2)

Without the secret state, an adversary that modifies the storage cannot make Get (t) return a content

other than the one stored for t , nor make the store accept a parent list other than the one recorded at

creation, except with probability \mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\mathrm{AEAD}} per forged ciphertext.

### S29 · Proof sketch.

[原文定位](https://arxiv.org/html/2611.18133v1#S6.2)

The key of t depends on its recorded parents through (1), and the parent tags are part of the

associated data. Changing the parent list either changes the key (a ciphertext under a key the adversary never

saw) or the associated data; both are ciphertext forgeries. Our test suite checks this case (a rewired summary

fails to decrypt).

∎

### S30 · What leaks

[原文定位](https://arxiv.org/html/2611.18133v1#S6.SS0.SSS0.Px1)

The lineage graph, object sizes and creation times are in clear: the store needs the parent tags to derive keys

before decrypting. After forgetting, the adversary therefore learns that some object with k children existed,

but not its content. Hiding the graph would require encrypting it under a key that is itself forward-secure; we

leave this to future work. The scheme also does not protect the model weights, RAM at the time of forgetting, or

copies made before the request (Lemma 1).

### S31 · Why the baselines fail the definition

[原文定位](https://arxiv.org/html/2611.18133v1#S6.SS0.SSS0.Px2)

Logical deletion keeps all keys (or no encryption at all): the adversary reads the challenge child.

Per-object keys (Holepunch-style) puncture only the forgotten object: its children keep their own keys.

Epoch keys (the fix proposed for soft-deleted vectors [6]) re-encrypt the other objects of

the forgotten object’s epoch under a fresh key, so every child remains readable. Each attack uses one forget and one

challenge child; Section 8 shows that real LLM pipelines create such children.

### S32 · 7 Implementation

[原文定位](https://arxiv.org/html/2611.18133v1#S7)

LinEra is a Python library of about 400 lines. It uses the cryptography package for ChaCha20-Poly1305 and

HKDF-SHA-256 and SQLite for storage. The GGM PPRF works on 32-bit tags and stores each frontier node as a

(depth, prefix, seed) triple; the state file is written with the temporary-file, fsync, rename sequence and

is meant to be sealed by the platform key store. Object keys are memoised in RAM; a forget request drops the cached

keys of its closure. The vector index of Section 5 stores each shard as one ciphertext and seals the

open shard on commit. The mem0 adapter takes about 140 lines. Three baselines share the same interface:

logical deletion (plaintext rows and an HNSW index [33] from hnswlib with soft

deletion, as offered by hnswlib), per-object keys (a GGM key per object, no lineage, in the

spirit of Holepunch [5]) and epoch keys (one key per epoch of five sessions; a

forget re-encrypts the rest of the epoch and destroys the old key, as proposed against soft-deleted vectors

[6]). In the two encrypted baselines the vector of an object is encrypted under the same

key as its text. A test suite (12 tests) checks puncturing, serialisation, closure erasure, theft after

forgetting, compaction, lineage tampering, key derivation along a 5,000-deep chain with a cold cache (derivation

is iterative, not recursive), shard rebuilds, stale shard backups, and the mem0 adapter.

### S33 · 8 Evaluation

[原文定位](https://arxiv.org/html/2611.18133v1#S8)

We answer four questions. Do forgotten secrets survive in an LLM-written memory under each scheme (E1, E2)? How

far does a forget request reach, and what controls it (E5)? What does the guarantee cost in answer quality (E3)?

What does it cost in time and space (E4)? We end with a case study on mem0.

### S34 · Machine and models

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS1.SSS0.Px1)

The memory writer, the re-deriver and the question answerer are always the same

open model, at temperature 0. The main runs use Qwen2.5-1.5B-Instruct [36] quantised to 4 bits

(Q4_K_M, llama.cpp) on CPU: the memory logs and the system costs come from one virtual machine with two cores of

an Intel Xeon at 2.1 GHz and 7.8 GiB of RAM, and every answer of Tables 4 and 5 was computed on one

Apple M5 Pro (llama.cpp 0.3.36, CPU only, fresh cache), so that each table comes from a single machine. To check

that our findings do not depend on one model family, we repeat the main runs on two conversations with

Llama-3.2-3B-Instruct [37] (4 bits). An extended campaign (Section 8.5) replays

everything with a larger writer, Qwen2.5-7B-Instruct in 16-bit precision (vLLM 0.33 [38], one NVIDIA H100), on all ten

LoCoMo conversations. Embeddings come from bge-small-en-v1.5 [39] (384 dimensions). The random seed

is 20261109 everywhere.

### S35 · Memory pipeline

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS1.SSS0.Px2)

We replay LoCoMo [40], a benchmark of very long two-person

conversations. Because the main writer runs on CPU, it covers the first 5 of the 10 conversations

(the extended campaign covers all of them):

128 sessions and 2,795 turns. For each session, in order, the pipeline retrieves the three

most similar earlier derived memories and asks the model for a summary and up to eight facts, as mem0-style

extractors do. The model wrote 967 derived memories (124,003 prompt tokens,

1.5 hours of generation). We log exactly what each prompt contained. Every scheme and every lineage

rule is then evaluated by replaying this log, so all of them store the very same texts written by the very same

model; only the recorded parents and the cryptography differ.

### S36 · Planted secrets

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS1.SSS0.Px3)

Before the run, we inserted one extra turn in a seeded quarter of the sessions:

35 canary turns such as “my new apartment door code is 28352, and the building manager is

called Thalwyndor”, built from four templates with a random five-digit number and an invented word. The model

treated them like any other turn. For example, it wrote the fact “Caroline’s new apartment door code is 28352,

and the building manager is called Thalwyndor.” It copied the exact secret into a derived memory for

14 of the 35 canaries, and the topic of the canary (“door code”, “locker”, and

so on) into a descendant for 22.

### S37 · Schemes

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS1.SSS0.Px4)

We compare logical deletion with a soft-deleting HNSW index, per-object keys, epoch keys, and

LinEra with the attributed and the sound rule (Section 7). The baselines erase the forgotten turn only,

which is their documented behaviour.

### S38 · 8.2 E1–E2: do forgotten secrets survive?

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS2)

The user asks to forget the 35 canary turns. The attacker then obtains every file (database, index,

state) and the current secret state, and tries four channels: (i) records it can read or decrypt that contain the

exact number or word; (ii) the exact secret anywhere in the raw bytes of the files, which catches deleted rows

left in free pages; (iii) the vectors it can read or decrypt: for each canary it ranks the true sentence against

99 decoys built from the same template with other numbers and words, and wins if the true one has the closest

vector, a strong attacker who knows the template, in the spirit of embedding inversion [32];

(iv) a readable descendant of the canary turn (ground truth: the model saw it) that mentions the canary’s topic.

Table 1: Erasure of planted secrets after a real LLM wrote the memory (LoCoMo, 128 sessions, 35 canary turns forgotten). The attacker holds every file and the current secret state. Columns count canaries (out of 35) recovered through each channel.

Scheme

Exact secret in

Exact secret in

Identified from

Topic in a

Any

Objects

readable records

raw bytes

vectors (1 of 100)

descendant

channel

erased

Logical deletion + soft-deleted HNSW

14

35

26

22

35

35

Per-object keys (no lineage)

14

0

8

22

22

35

Epoch keys

14

0

8

22

22

35

LinEra, attributed rule

0

0

0

3

3

56

LinEra, sound rule

0

0

0

0

0

526

Table 1 gives the results. Logical deletion loses everything: the deleted turns stay in free SQLite

pages (35 of 35) and their vectors come back after an undelete

of the soft-deleted HNSW points (26 identified). Encryption with per-object

or epoch keys removes these storage residues, but not the model’s copies: the summaries and facts written from the

canary turns are still readable, and leak the exact secret for 14 canaries, the

topic for 22, and enough for the vector attack in

8 cases. In total 22 of the 35 forgotten

canaries leak. LinEra with the attributed rule never leaks an exact secret, but still leaks the topic of

3 canaries: the attribution function missed the canary turn when the

model folded it into a summary. LinEra with the sound rule leaks nothing through any channel. It erases

526 objects to do so, against 56 for the attributed rule:

this is the price we study next.

### S39 · 8.3 E5: how far does a forget request reach?

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS3)

Table 2: Lineage statistics and forgetting radius on the LoCoMo log. Descendants: derived objects erased by forgetting one turn. Radius: share of derived memories erased when a random fraction of turns is forgotten (mean of 3 seeds). †Structural what-if on the same log: the parent sets that the alternative pipeline would record.

Lineage rule

Mean

Descendants of one turn

Derived memories erased

parents

mean

p95

max

1%

5%

10%

Sound (as run, retrieves summaries)

24.8

58.2

210

234

74.8%

99.0%

99.7%

Attributed (top-3 context items)

3.0

2.5

3

166

19.4%

38.0%

59.3%

Flat derivation†

–

27.4

89

221

59.7%

98.2%

99.7%

Session-local†

–

7.6

9

9

18.9%

65.7%

86.6%

Figure 2: Share of derived memories erased by the sound rule when a random fraction of turns is forgotten, for writers

with different context sizes (LoCoMo conversations 0–1, same LLM). Markers: measured (mean of 3 seeds). Lines: the

fan-in law 1-(1-p)^{f} averaged over the measured fan-in distribution, with no fitted parameter.

Table 2 describes the lineage graph that the model’s prompts induce. Under the sound rule a derived

memory has 24.8 parents on average and, through retrieved summaries, 167.1

source ancestors. Forgetting one turn erases 58.2 derived memories on average.

When a random 1% of the turns is forgotten, 74.8% of all derived memories disappear; at 5%,

almost all of them. Two structural what-ifs on the same log show where this comes from. Flat derivation (the

writer is shown the turns of the retrieved sessions instead of their summaries) removes chains, but each memory

still has about a hundred source parents, and the radius at 1% only drops to 59.7%. What matters

is the number of source turns in the writer’s context, its fan-in f : a memory survives a random forget

rate p with probability about (1-p)^{f} (Fig. 2). A typical

session writer has f in the hundreds once retrieval is counted.

The remedy is to keep the writer’s context small. We ran the same model a second time on conversations 0 and 1,

now extracting up to three facts from each window of four consecutive turns, with no retrieval of earlier memories

(214 short calls instead of 38 long ones). The sound rule is unchanged, but the

mean fan-in drops from 126.2 to

3.8 source turns, and the forgetting radius at 1% falls from

64.4% to 3.9%

(33.0% at 10%, against 100.0%).

The fan-in law predicts these values closely: 3.7% and

67.3% at 1%. Security does not change: on the

11 canaries of these conversations, the windowed writer copied the exact secret into a fact

9 times; logical deletion leaks 11 of them, per-object and epoch keys

10, and LinEra with the sound rule none, while erasing only

40 objects.

### S40 · 8.4 E3: what does the guarantee cost in answer quality?

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS4)

We forget a random 1%, 5% or 10% of the turns (nested sets, three seeds) and score only the questions whose

evidence turns all survive: the others are meant to become unanswerable. We use two views of the store:

facts-only, where the agent retrieves derived memories only (as mem0 does), and hybrid, where the

encrypted raw turns are also retrievable.

Table 3: Retrieval utility on LoCoMo after forgetting: share of retained questions for which a top-10 hit comes from an evidence session (mean of 3 seeds). Facts-only: the store keeps derived memories only (mem0-like); hybrid: raw turns are kept too.

Facts-only

Hybrid

Condition

1%

5%

10%

1%

5%

10%

No forgetting

63.2%

79.5%

No lineage (logical, per-object, epoch)

63.1%

63.0%

62.9%

79.4%

79.3%

79.5%

LinEra, attributed

61.6%

59.0%

54.1%

79.4%

78.8%

78.5%

LinEra, sound

18.9%

1.8%

0.4%

70.2%

67.6%

68.3%

### S41 · Retrieval

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS4.SSS0.Px1)

Table 3 reports how often a top-10 hit comes from an evidence session, over

760 questions (category 5, adversarial, excluded). Schemes without lineage lose nothing, because they

erase almost nothing. The sound rule makes the facts-only store collapse, from 63.2% to

18.9% at 1%: this is the radius of Section 8.3. The hybrid store degrades much less

(79.5% to 70.2% at 1%, 68.3% at 10%),

because surviving raw turns still carry most of the evidence. The attributed rule keeps utility close to the

baseline, but, as Table 1 showed, at the price of leaks.

Table 4: Answer quality from the surviving memory (token F1, %), share of “unknown” answers (%) and number of sessions re-summarised. Same LLM for writing, re-deriving and answering; only questions whose evidence survives are scored.

LoCoMo (conv. 0–1)

LongMemEval-S subset

Condition

F1

unk.

re-der.

F1

unk.

re-der.

No forgetting

12.9

0

–

20.0

0

–

No lineage, 1%

12.9

0

–

20.0

0

–

LinEra attributed, 1%

12.9

0

–

20.0

0

–

LinEra sound, 1%

10.5

0

–

18.8

0

–

LinEra sound + re-derivation, 1%

17.2

0

26

20.1

0

4

No lineage, 10%

12.9

0

–

20.0

0

–

LinEra attributed, 10%

11.6

0

–

23.8

0

–

LinEra sound, 10%

7.1

0

–

12.6

0

–

LinEra sound + re-derivation, 10%

11.7

0

38

24.3

0

53

### S42 · Answers

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS4.SSS0.Px2)

Table 4 closes the loop with the same LLM answering 60 sampled questions from

the facts-only store of conversations 0 and 1. The small model sets a low ceiling (token F1

12.9 without forgetting, bootstrap standard deviation 2.1) and a floor

of 7.1 when the store is empty, which is the case for the sound rule at 10%. At 1% the

sound rule keeps 95 of 300 derived memories and F1 drops to

10.5. Re-derivation removes the loss: after re-summarising the

26 affected sessions (14 minutes on CPU), F1 is

17.2 at 1% and 11.7 at 10%

(38 sessions, 20 minutes): above the no-forgetting level at 1%,

and within one standard deviation of it at 10%.

Re-derived memories are written from fewer turns and appear slightly easier to retrieve; we do not read more into

this difference, which is within two standard deviations. The guarantee is kept: re-derived memories have only

surviving parents.

### S43 · Small-context writing

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS4.SSS0.Px3)

The windowed writer of Section 8.3 changes the picture. On the same 60

questions it answers better than the session writer even without forgetting (F1 24.1

against 12.9): short excerpts give the small model less to summarise away. Under the sound

rule, forgetting 1% of the turns leaves F1 at 24.1, and 10% at

21.3 (373 of 557 facts survive).

Re-derivation is cheap because only the windows that lost a turn are rewritten: 8

short calls at 1% and 67 at 10% (11 minutes), giving F1

24.2 and 22.7. In short, with a small-context writer the

sound rule costs almost nothing in answer quality.

### S44 · LongMemEval

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS4.SSS0.Px4)

We repeated phases A and B on a seeded subset of LongMemEval-S [41]:

six questions of each of four types (multi-session, temporal reasoning, knowledge update, single-session user),

each with its own history made of its evidence sessions and one distractor, user turns only

(76 sessions, 405 turns, 514 derived memories). These histories are short, so the

sound-rule radius is smaller than on LoCoMo (9.9% of derived memories at 1%,

66.8% at 10%) and retrieval of evidence sessions saturates. The answer-quality trend is the same

(right half of Table 4): the sound rule costs little at 1% and much at 10%, and re-derivation recovers it.

With 16 questions the standard deviation is about 7.4 points, so we read only the

direction of these differences.

### S45 · Size of the writer context

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS4.SSS0.Px5)

Table 5 and Fig. 2 vary the window from 2 to 16

turns on conversations 0 and 1. The fan-in law holds at every size, with no fitted parameter. The radius at 1%

grows with the window, from 2.0% (2 turns) to

12.0% (16 turns), against 64.4%

for the session writer. Answer quality does not fall when the window shrinks: F1 without forgetting is

23.5 with 2-turn windows and 24.1

with 4, against 20.7 with 8, 18.2

with 16 and 12.9 for whole sessions. In every configuration

LinEra leaks no canary, while per-object keys leak most of them. Note the tension for schemes without lineage:

small-context writers copy secrets verbatim more often (per-object keys leak

11 of 11 canaries with 2-turn windows,

7 with the session writer), so the configuration that is best for utility is

also the one where lineage matters most.

Table 5: Writer context size and model family (LoCoMo conversations 0–1, sound rule). Fan-in: mean number of source turns behind a derived memory. Erased: share of derived memories erased when a random 1% or 10% of turns is forgotten (3 seeds); predicted: fan-in law. F1: answers from the facts-only store (60 questions); rd: after re-derivation. Leaks: forgotten canaries recovered by any channel with per-object keys | with LinEra.

Writer

LLM

Derived

Fan-in

Erased at 1%

Erased

F1

Leaks

calls

memories

measured

predicted

at 10%

none

1%

1%+rd

10%

Session writer (Qwen2.5-1.5B)

38

300

126.2

64.4%

67.3%

100.0%

12.9

10.5

17.2

7.1

7/11 | 0/11

16-turn windows (Qwen2.5-1.5B)

70

197

11.7

12.0%

11.0%

66.8%

18.2

16.4

–

11.3

6/11 | 0/11

8-turn windows (Qwen2.5-1.5B)

116

325

7.0

7.0%

6.8%

51.7%

20.7

21.6

–

17.8

8/11 | 0/11

4-turn windows (Qwen2.5-1.5B)

214

557

3.8

3.9%

3.7%

33.0%

24.1

24.1

24.2

21.3

10/11 | 0/11

2-turn windows (Qwen2.5-1.5B)

409

958

2.0

2.0%

1.9%

18.6%

23.5

23.3

–

18.6

11/11 | 0/11

Session writer (Llama-3.2-3B)

38

342

141.9

63.2%

70.7%

100.0%

28.5

16.1

26.9

1.7

10/11 | 0/11

### S46 · A second model family

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS4.SSS0.Px6)

To check that these effects do not depend on one model, we replayed conversations 0

and 1 with Llama-3.2-3B-Instruct as the session writer (same prompts, same canaries). This model copies secrets

verbatim far more often: the exact secret reached a derived memory for 10

of 11 canaries. Per-object and epoch keys therefore leak

10 of them, logical deletion

11, the attributed rule

1, and the sound rule none. Its fan-in

(141.9 source turns) gives a radius of

63.2% at 1%, close to the law’s

70.7%. The stronger model also makes the utility trade-off

clearer: F1 is 28.5 without forgetting,

16.1 under the sound rule at 1%, and

26.9 after re-derivation.

### S47 · 8.5 A larger writer on all conversations

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS5)

Table 6: Extended campaign: Qwen2.5-7B-Instruct writes, re-derives and answers (vLLM, one GPU). LoCoMo: all ten conversations; LongMemEval-S: 100 histories. Fan-in: mean number of source turns behind a derived memory (sound rule). Leaks: forgotten canaries recovered by any channel (Section 8.2). Erased: share of derived memories erased by the sound rule when a random 1% or 10% of turns is forgotten (3 seeds); predicted: fan-in law. F1: token F1 (%) from the facts-only store over every eligible question; rd: after re-derivation.

Writer

Derived

Fan-in

Leaks

Erased at 1%

Erased

F1

memories

logical

obj./ep.

attr.

sound

meas.

pred.

at 10%

none

1%

1%+rd

10%

10%+rd

LoCoMo, session writer

2,229

181.5

70

67

13

0

73.0%

77.2%

99.6%

27.8

13.8

27.9

2.0

27.3

LoCoMo, 4-turn windows

4,172

3.8

70

69

0

0

3.8%

3.8%

32.7%

31.8

30.7

31.8

26.6

31.9

LongMemEval-S, session writer

2,247

11.1

–

–

–

–

10.4%

–

65.5%

27.8

26.9

28.7

12.4

29.7

The runs above use small models on CPU. We replayed the whole pipeline with Qwen2.5-7B-Instruct on one GPU, on all

ten LoCoMo conversations (272 sessions, 5,953 turns, 71 canaries

from the same templates and seed), with both the session writer and four-turn windows, and on 100 LongMemEval-S

histories (25 questions of each of the four types). Questions are no longer sampled: we score every question whose

evidence survives. Table 6 summarises E1–E5 for this writer.

### S48 · Leaks

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS5.SSS0.Px1)

The larger model copies the exact secret into a derived memory for 60 of the

71 canaries (68 with four-turn windows). Logical deletion leaks

70 of them through some channel, and per-object and epoch keys

67, entirely through the model’s copies (the exact secret is readable in a derived

memory for 60 of them). The attributed rule leaks the topic of

13 canaries with the session writer and none with windows. The sound rule leaks

none in either setting.

### S49 · Radius

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS5.SSS0.Px2)

The session writer has a mean fan-in of 181.5 source turns, and forgetting 1% of the

turns erases 73.0% of the derived memories, against 77.2% predicted by

the fan-in law. Four-turn windows bring the fan-in down to 3.8 and the radius to

3.8% (predicted 3.8%), and to 32.7% at 10%.

The law thus holds, with no fitted parameter, for another model size, another inference engine and five times more

history.

### S50 · Answers

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS5.SSS0.Px3)

Over 1,323 LoCoMo questions (bootstrap standard deviation about

0.9 points), the session writer reaches F1 27.8 without

forgetting. The sound rule drops it to 13.8 at 1%, where

831 of 2,229 derived memories survive, and to

2.0 at 10%, where none does. Re-derivation restores it: F1

27.9 at 1% (169 sessions,

19 minutes) and 27.3 at 10%

(272 sessions, 27 minutes). As with the small model,

the windowed writer answers better even without forgetting (31.8), keeps

30.7 at 1% and 26.6 at 10% under the sound rule, and

returns to 31.8 and 31.9 after re-deriving

57 and 498 short windows. On LongMemEval-S

(77 eligible questions, standard deviation about 3.6 points), the sound rule

costs little at 1% (26.9 against 27.8) and much at 10%

(12.4), and re-derivation brings F1 to 28.7 and

29.7.

A larger writer answers better but changes none of our conclusions: what leaks after deletion is the model’s own

copies, the sound rule leaks nothing, the radius follows the fan-in law, and small windows with re-derivation make the

guarantee almost free in answer quality.

### S51 · 8.6 Case study: mem0

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS6)

We ran mem0 2.2.1 end to end, with the same local model as its fact extractor, on six user messages, two of which

contain secrets (a door code with the manager’s name, and a vet confirmation number). The extraction prompt of

mem0 alone is longer than 8,000 tokens, so this experiment uses a 16k-token context.

### S52 · Vanilla mem0

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS6.SSS0.Px1)

With its default on-disk stores (Qdrant and a SQLite history), mem0 wrote 11

memories. We served the erasure request the way mem0 offers it: search the memories about each forgotten topic

and call delete on every match. This removed 3 memories, and no live memory mentions a

secret any more. Yet all 3 secrets are still in the files, in history.db, qdrant/collection/mem/storage.sqlite: the history database keeps

the text of deleted memories by design, and the SQLite file of the vector store still contains them.

### S53 · mem0 with LinEra

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS6.SSS0.Px2)

With the adapter of Section 5, forgetting the two messages erased

12 objects. An attacker holding every file and the current state finds no secret, neither in

decryptable records (0) nor in raw bytes (0). The run also shows the radius

at work in a real framework: because mem0 shows its extractor the last ten messages, every memory written after a

forgotten message has it as a parent, and only 1 of the 11 memories survives. With mem0’s default

context, honouring erasure soundly means re-deriving; a smaller extraction window, as in Section 8.3, makes this

cheap.

### S54 · Longer run, larger extractor

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS6.SSS0.Px3)

We repeated the case study with Qwen2.5-7B-Instruct as mem0’s extractor and

60 user messages. Vanilla mem0 deleted 20 memories on request, and

6 secrets were still in history.db afterwards. With LinEra, forgetting erased

131 objects, only 3 of the 130 memories survived, and the

attacker found no secret, neither in decryptable records (0) nor in raw bytes

(0).

### S55 · 8.7 E4: system costs

[原文定位](https://arxiv.org/html/2611.18133v1#S8.SS7)

Table 7: System costs of LinEra (Python, one process on the 2-core Intel Xeon at 2.1 GHz). Write includes the vector index; search is a warm top-10 scan over all shards; forget includes the closure, the puncture, the atomic state write and the shard rebuilds (median of 100 random source turns); state is the PPRF key after these forgets.

Regime

Objects

Write

Read

Search

Forget

Descendants

State

Rotate

DB

(ms)

(ms)

(ms)

(ms)

(median)

(KiB)

(s)

(MiB)

Chained

10,013

0.13

0.16

2

11

1400

95.7

0.3

18

Flat

10,013

0.13

0.13

2

7

9

95.8

0.4

18

Chained

100,006

0.16

1.36

30

60

13023

95.2

2.9

177

Flat

100,006

0.19

0.17

28

7

9

95.9

5.1

178

Flat

1,000,029

0.28

0.16

326

9

9

95.4

59.9

1775

Table 7 measures the library on synthetic workloads shaped like our LLM log (sessions of 22 sources and 9

derived objects with 384-dimensional vectors), up to a million objects, in plain Python. Writing an object, its

key derivation and its vector costs 0.28 ms at 10^{6} objects, and

reading it with a cold key cache 0.16 ms. A forget request, which includes

the closure, the puncture, the atomic state write and the shard rebuilds, takes

9.05 ms (median) at 10^{6} objects. After 100 forgets the PPRF state

is 95.4 KiB, and compaction of a million objects takes

59.9 s and brings the state back to a single node. The warm search scan over

all shards (326 ms at 10^{6} ) is the main cost and would use an

approximate index per shard in production.

The two regimes confirm Section 8.3 at scale. With flat lineage (sources only as parents) the closure of a

forgotten turn stays at 9 objects from 10^{4} to 10^{6}

objects. With chained lineage (the writer retrieves earlier derived memories) it grows with the history, to a

median of 13,023 objects at 10^{5} , and a forget takes

59.6 ms. In our real LLM run, LinEra added about

0.11 ms per written object and 5.7 ms per forget request, negligible next

to the 1.5 hours the model spent writing the memory.

### S56 · Choice of lineage rule

[原文定位](https://arxiv.org/html/2611.18133v1#S9.SS0.SSS0.Px1)

The sound rule is the only one with a guarantee, and it costs nothing to implement: the hook sees the prompt.

Its price is the forgetting radius, and our measurements give a simple design rule for memory pipelines that

must honour erasure requests: keep the writer’s context small. A memory written from f source turns

survives a forget rate p with probability about (1-p)^{f} ; session summaries that also read older summaries

have f in the hundreds, four-turn windows have f\approx 4 . In our runs the small-context writer was also the

more useful one, and re-deriving after forgetting was cheap. The attributed rule is useful

as a utility knob, but a deployment that uses it should not claim erasure of derived data.

### S57 · Reading Article 17

[原文定位](https://arxiv.org/html/2611.18133v1#S9.SS0.SSS0.Px2)

The GDPR gives data subjects a right to erasure “without undue delay” [2]. For an agent memory,

the hard part is not the deletion of the message the user points at, but of what the system inferred from it.

LinEra turns that into a property of the storage layer: once the request is processed, the memory operator can

show that no key exists, anywhere, that decrypts the forgotten message or its derivatives, including in backups.

This is a stronger statement than a deletion receipt [3], and it holds against the

operator itself after the fact. It does not cover the model weights, which is the domain of machine unlearning

[19], nor other sources that repeat the same fact.

### S58 · Deployment

[原文定位](https://arxiv.org/html/2611.18133v1#S9.SS0.SSS0.Px3)

In a hosted memory service the state S is small (about one kilobyte per forget request before compaction, Section 8.7) and can

live in a hardware security module or a TPM-sealed file, while the encrypted store stays in ordinary databases and

backups. Because forgetting is a key operation, it reaches backups that the operator cannot rewrite, which is the

classic argument for cryptographic erasure [16]. Multi-tenant services keep one state per user.

### S59 · Limitations

[原文定位](https://arxiv.org/html/2611.18133v1#S9.SS0.SSS0.Px4)

Our LLM experiments use open models of at most 7B parameters: Qwen2.5-1.5B on five LoCoMo conversations (two for

the main question-answering study, with 60 sampled questions) and a 24-question subset of LongMemEval-S,

Llama-3.2-3B on two conversations, and Qwen2.5-7B on all ten conversations and 100 LongMemEval-S histories. Frontier

models may copy secrets verbatim more or less often, which changes how much the baselines leak but not the guarantee

of LinEra. Exact answers also depend on the inference engine and hardware: rerunning the same quantised model on

another CPU changed a few answers, so we compare conditions only within a table computed on one machine. The lineage graph leaks its shape. Lineage capture assumes that

the hook sees the whole prompt; tools that read memory outside the framework would bypass it. Finally, the

attributed rule we test is deliberately simple; better attribution would raise utility but would still not give a

guarantee.

### S60 · 10 Conclusion

[原文定位](https://arxiv.org/html/2611.18133v1#S10)

Agent memories are mostly made of what the agent wrote itself. Forgetting a user’s input therefore means forgetting

its lineage. We defined this property against an adversary that later steals the storage and the current keys,

built LinEra from a puncturable PRF and a key graph that follows the lineage, proved it secure, and showed on a real

LLM pipeline that the usual deletion methods leave the forgotten information readable while LinEra does not. The

price is a larger forgetting radius, which follows a simple fan-in law and which small-context writing and re-derivation bring down sharply. Two questions remain

open: hiding the shape of the lineage graph, and connecting storage-level erasure with the unlearning of model

weights.

### S61 · Artifact availability

[原文定位](https://arxiv.org/html/2611.18133v1#Sx1)

The implementation of LinEra, the baselines, the canary generator, the logs of every LLM call (prompts, outputs and

model file digests) and the scripts that produce every number and table of this paper are publicly available at

https://github.com/yulliwasameur/linera and archived on Zenodo [42] (doi:10.5281/zenodo.24166476).

The code is released under the MIT licence. The logs contain text derived from LoCoMo and LongMemEval and are

released under the terms of those datasets; the datasets themselves are not redistributed, and the scripts download

them from their original sources. All runs use seed 20261109.

### S62 · Data availability

[原文定位](https://arxiv.org/html/2611.18133v1#Sx2)

The code, the logs of every LLM call and the scripts that produce every number of this paper are deposited on

Zenodo [42] (doi:10.5281/zenodo.24166476)

and mirrored at https://github.com/yulliwasameur/linera. LoCoMo and LongMemEval are public datasets and are not

redistributed.

### S63 · CRediT authorship contribution statement

[原文定位](https://arxiv.org/html/2611.18133v1#Sx3)

Yulliwas Ameur: Conceptualization, Methodology, Software, Formal analysis, Investigation, Data curation,

Visualization, Writing – original draft, Writing – review & editing.

Billal Mokhtari: Investigation, Software, Validation, Data curation, Writing – review & editing.

Samia Bouzefrane: Supervision, Writing – review & editing.

### S64 · Declaration of competing interest

[原文定位](https://arxiv.org/html/2611.18133v1#Sx4)

The authors declare that they have no known competing financial interests or personal relationships that could

have appeared to influence the work reported in this paper.

### S65 · Funding

[原文定位](https://arxiv.org/html/2611.18133v1#Sx5)

This work was supported by a French government grant managed by the Agence Nationale de la Recherche under the

“Investissements d’avenir” program (reference “ANR-21-ESRE-0051”), through the MesoNET computing resources

used for the GPU experiments. The funding source had no involvement in the study design, in the collection, analysis

and interpretation of data, in the writing of the report, or in the decision to submit the article for publication.

### S66 · Acknowledgements

[原文定位](https://arxiv.org/html/2611.18133v1#Sx6)

Centre de Calcul Intensif d’Aix-Marseille is acknowledged for granting access to its high performance computing

resources.

### S67 · Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

[原文定位](https://arxiv.org/html/2611.18133v1#Sx7)

During the preparation of this work the authors used Claude (Anthropic) to assist with writing code and experiment

scripts, and with drafting, editing and formatting parts of the text. The research questions, the reading and

analysis of the literature, and the scientific choices and conclusions are the authors’ own. After using this tool,

the authors reviewed and edited the content as needed and take full responsibility for the content of the published

article.

### S68 · References

[原文定位](https://arxiv.org/html/2611.18133v1#bib)

[1]

P. Chhikara, D. Khant, S. Aryan, T. Singh, D. Yadav, Mem0: Building

production-ready AI agents with scalable long-term memory, arXiv:2504.19413

(2025).

arXiv:2504.19413.

[2]

European Parliament and Council, Regulation (EU) 2016/679 (general data

protection regulation), article 17: Right to erasure, Official Journal of the

European Union, L 119 (2016).

[3]

P. Singhal, ForgetAgent: Verifiable deletion in multi-layer memory

architectures for LLM agents, International Journal for Research in Applied

Science and Engineering Technology (2026).

doi:10.22214/ijraset.2026.78270.

[4]

C. Yao, Y. Wei, Z. Huang, J. Qian, C. Chen, S. Lu, C. Wu, L. He, Forgetting

without restarting: Execution-state unlearning for stateful LLM agents,

arXiv:2609.04875 (2026).

arXiv:2609.04875.

[5]

Z. Ratliff, W. Goh, A. Wieland, J. Mickens, R. Williams, Holepunch: Fast,

secure file deletion with crash consistency, in: Proc. IEEE Symposium on

Security and Privacy, 2024.

doi:10.1109/SP54263.2024.00237.

[6]

C. Chakraborttii, J. García Alvarado, S. Abdulofizova, S. Dwivedi, Ghost

vectors: Soft-deleted embeddings remain reconstructible in HNSW vector

databases, arXiv:2606.18497 (2026).

arXiv:2606.18497.

[7]

D. Boneh, B. Waters, Constrained pseudorandom functions and their applications,

in: Advances in Cryptology – ASIACRYPT 2013, Vol. 8270 of LNCS, Springer,

2013, pp. 280–300.

doi:10.1007/978-3-642-42045-0_15.

[8]

O. Goldreich, S. Goldwasser, S. Micali, How to construct random functions,

Journal of the ACM 33 (4) (1986) 792–807.

doi:10.1145/6490.6503.

[9]

A. Kiayias, S. Papadopoulos, N. Triandopoulos, T. Zacharias, Delegatable

pseudorandom functions and applications, in: Proc. ACM CCS, 2013, pp.

669–684.

doi:10.1145/2508859.2516668.

[10]

E. Boyle, S. Goldwasser, I. Ivan, Functional signatures and pseudorandom

functions, in: Public-Key Cryptography – PKC 2014, Vol. 8383 of LNCS,

Springer, 2014, pp. 501–519.

doi:10.1007/978-3-642-54631-0_29.

[11]

G. Fuchsbauer, M. Konstantinov, K. Pietrzak, V. Rao, Adaptive security of

constrained PRFs, in: Advances in Cryptology – ASIACRYPT 2014, Vol. 8874

of LNCS, Springer, 2014, pp. 82–101.

doi:10.1007/978-3-662-45608-8_5.

[12]

M. D. Green, I. Miers, Forward secure asynchronous messaging from puncturable

encryption, in: Proc. IEEE Symposium on Security and Privacy, 2015, pp.

305–320.

doi:10.1109/SP.2015.26.

[13]

D. Derler, K. Gellert, T. Jager, D. Slamanig, C. Striecks, Bloom filter

encryption and applications to efficient forward-secret 0-RTT key exchange,

Journal of Cryptology 34 (2) (2021).

doi:10.1007/s00145-021-09374-3.

[14]

N. Aviram, K. Gellert, T. Jager, Session resumption protocols and efficient

forward security for TLS 1.3 0-RTT, Journal of Cryptology 34 (3) (2021).

doi:10.1007/s00145-021-09385-0.

[15]

M. Backendal, F. Günther, K. G. Paterson, Puncturable key wrapping and its

applications, in: Advances in Cryptology – ASIACRYPT 2022, Vol. 13792 of

LNCS, Springer, 2022, pp. 651–681.

doi:10.1007/978-3-031-22966-4_22.

[16]

J. Reardon, D. Basin, S. Capkun, SoK: Secure data deletion, in: Proc. IEEE

Symposium on Security and Privacy, 2013, pp. 301–315.

doi:10.1109/SP.2013.28.

[17]

J. Wei, X. Chen, J. Wang, X. Huang, W. Susilo, Securing fine-grained data

sharing and erasure in outsourced storage systems, IEEE Transactions on

Parallel and Distributed Systems 34 (2) (2023) 552–566.

doi:10.1109/TPDS.2022.3225274.

[18]

Y. Yang, H. Ma, J. Zhang, Y. Li, B. Li, W. Wang, EPCS: Erasable and portable

cloud storage with oblivious key management, IEEE Transactions on Information

Forensics and Security (2026).

doi:10.1109/TIFS.2026.3737708.

[19]

L. Bourtoule, V. Chandrasekaran, C. A. Choquette-Choo, H. Jia, A. Travers,

B. Zhang, D. Lie, N. Papernot, Machine unlearning, in: Proc. IEEE Symposium

on Security and Privacy, 2021, pp. 141–159.

doi:10.1109/SP40001.2021.00019.

[20]

J. Lin, G. Xu, Z. Xu, J. Chen, X. Lan, Can agents truly forget? explore machine

unlearning for LLM agents, arXiv:2610.17659 (2026).

arXiv:2610.17659.

[21]

J. Liu, M. Li, Deletion is not forgetting: Behavioral residuals of deleted

memories in stateful LLM agents, SSRN preprint (2026).

doi:10.2139/ssrn.7428966.

[22]

A. Mukkuzhi, N. Uwayisenga, Y. Bizualem, J. Kammerzell, C. Chakraborttii, Ghost

echoes: Semantic erasure failure in retrieval-backed applications,

arXiv:2608.20352 (2026).

arXiv:2608.20352.

[23]

C. Ouyang, R. Hou, MemLineage: Lineage-guided enforcement for LLM agent

memory, arXiv:2605.14421 (2026).

arXiv:2605.14421.

[24]

Y. Zhao, C. Dai, M. Kou, Y. Xiu, MemoRepair: Barrier-first cascade repair in

agentic memory, arXiv preprint arXiv:2605.07242 (2026).

arXiv:2605.07242.

[25]

B. Wang, F. Wang, P. Wang, J. Cong, Y. Yu, Y. Yin, Z. Han, B. Wei, Agentic

unlearning: When LLM agent meets machine unlearning, arXiv preprint

arXiv:2602.17692 (2026).

arXiv:2602.17692.

[26]

B. Xie, C. Wang, G. Ge, S. Wang, F. Niu, H. Zhang, W. Wang, Can agents forget

when asked? A benchmark for memory unlearning in LLM agents, arXiv

preprint arXiv:2610.18052 (2026).

arXiv:2610.18052.

[27]

Y. Ameur, T. Madani, S. Bouzefrane, Recovery budgets for persistent AI-agent

memory: Bounding revocation liability, Preprint, Research Square; artifact:

Zenodo, doi:10.5281/zenodo.23626873 (2026).

[28]

H. Krawczyk, Cryptographic extraction and key derivation: The HKDF scheme,

in: Advances in Cryptology – CRYPTO 2010, Vol. 6223 of LNCS, Springer, 2010,

pp. 631–648.

doi:10.1007/978-3-642-14623-7_34.

[29]

H. Krawczyk, P. Eronen, HMAC-based extract-and-expand key derivation function

(HKDF), RFC 5869 (2010).

doi:10.17487/RFC5869.

[30]

Y. Nir, A. Langley, ChaCha20 and Poly1305 for IETF protocols, RFC 8439

(2018).

doi:10.17487/RFC8439.

[31]

P. Rogaway, Authenticated-encryption with associated-data, in: Proc. ACM CCS,

2002, pp. 98–107.

doi:10.1145/586110.586125.

[32]

J. Morris, V. Kuleshov, V. Shmatikov, A. Rush, Text embeddings reveal (almost)

as much as text, in: Proc. EMNLP, 2023.

doi:10.18653/v1/2023.emnlp-main.765.

[33]

Y. A. Malkov, D. A. Yashunin, Efficient and robust approximate nearest neighbor

search using hierarchical navigable small world graphs, IEEE Transactions on

Pattern Analysis and Machine Intelligence 42 (4) (2020) 824–836.

doi:10.1109/TPAMI.2018.2889473.

[34]

M. Bellare, P. Rogaway, Random oracles are practical: A paradigm for designing

efficient protocols, in: Proc. ACM CCS, 1993, pp. 62–73.

doi:10.1145/168588.168596.

[35]

M. Bellare, New proofs for NMAC and HMAC: Security without collision

resistance, Journal of Cryptology 28 (4) (2015) 844–878.

doi:10.1007/s00145-014-9185-x.

[36]

Qwen Team, Qwen2.5 technical report, arXiv:2412.15115 (2024).

arXiv:2412.15115.

[37]

A. Grattafiori, et al., The Llama 3 herd of models, arXiv:2407.21783 (2024).

arXiv:2407.21783.

[38]

W. Kwon, Z. Li, S. Zhuang, Y. Sheng, L. Zheng, C. H. Yu, J. E. Gonzalez,

H. Zhang, I. Stoica, Efficient memory management for large language model

serving with PagedAttention, in: Proc. ACM SOSP, 2023, pp. 611–626.

[39]

S. Xiao, Z. Liu, P. Zhang, N. Muennighoff, D. Lian, J.-Y. Nie, C-Pack: Packed

resources for general Chinese embeddings, arXiv:2309.07597 (2023).

arXiv:2309.07597.

[40]

A. Maharana, D.-H. Lee, S. Tulyakov, M. Bansal, F. Barbieri, Y. Fang,

Evaluating very long-term conversational memory of LLM agents, in: Proc.

ACL (Volume 1: Long Papers), 2024, pp. 13851–13870.

doi:10.18653/v1/2024.acl-long.747.

[41]

D. Wu, H. Wang, W. Yu, Y. Zhang, K.-W. Chang, D. Yu, LongMemEval:

Benchmarking chat assistants on long-term interactive memory, in: Proc. ICLR,

2025, arXiv:2410.10813.

[42]

Y. Ameur, B. Mokhtari, S. Bouzefrane, LinEra: Lineage-complete,

forward-secure erasure for LLM-agent memory (code and LLM logs), version

1.0.0 [software], Zenodo (2026).

doi:10.5281/zenodo.24166476.

### S69 · Appendix A Proof of Theorem 1

[原文定位](https://arxiv.org/html/2611.18133v1#A1)

We write \Pr[H_{i}] for the probability that b^{\prime}=b in game H_{i} , so that

\mathrm{Adv}^{\mathrm{lcfs}}_{\textsc{LinEra}}(\mathcal{A})=2\,|\Pr[H_{0}]-\tfrac{1}{2}| . All oracles are lazily sampled tables

shared by the challenger and \mathcal{A} ; the challenger’s own queries are not visible to \mathcal{A} .

### S70 · H_{0}

[原文定位](https://arxiv.org/html/2611.18133v1#A1.SS0.SSS0.Px1)

The real game \mathbf{G}^{\mathrm{lcfs}}_{\textsc{LinEra}}(\mathcal{A}) . A Rotate call replaces

the whole PPRF key by a fresh one; since a discarded key is never given to \mathcal{A} , we treat it below as a key

in which every point is punctured.

### S71 · H_{1} : punctured leaves become uniform

[原文定位](https://arxiv.org/html/2611.18133v1#A1.SS0.SSS0.Px2)

Call a GGM node hidden if it is a prefix of a punctured tag (root and leaf included) and does not belong to

the key returned by Corrupt. There are at most |\Phi|(n+1) hidden nodes per key. A hidden node is either

the root, which is uniform, or the output G_{b}(s) of a hidden parent s . Revealed nodes are children of hidden nodes

(the siblings kept by Puncture) or descend from revealed nodes. In H_{1} the challenger answers every

evaluation that passes through a hidden node with fresh uniform values, kept consistent across calls, instead of

querying G . The two games differ only if \mathcal{A} queries G on (b\|s) for a hidden seed s . Until that

event, each hidden seed is uniform in \{0,1\}^{\lambda} given \mathcal{A} ’s view: the root is sampled uniformly,

and the value of a hidden non-root node is a random-oracle output on an input that \mathcal{A} has not queried

(by induction from the root). A union bound over the q_{G} queries gives

|\Pr[H_{0}]-\Pr[H_{1}]|\leq q_{G}\,|\Phi|\,(n+1)/2^{\lambda}.

In H_{1} the leaf value r_{t}=F(S,t) of every t\in\Phi is uniform and independent of \mathcal{A} ’s view.

### S72 · H_{2} : closure keys become uniform

[原文定位](https://arxiv.org/html/2611.18133v1#A1.SS0.SSS0.Px3)

Order the keys derived during the game by creation time. In H_{2} , every object key k_{o} with o\in\mathsf{Cl}(\Phi) and

every shard key whose shard version contains a member of \mathsf{Cl}(\Phi) is replaced by a fresh uniform string, used

consistently. We argue by induction that each replaced key is the HKDF output on an input x that contains a block

which is uniform and hidden:

1.

a source o\in\mathsf{Cl}(\Phi) is in \Phi (sources have no ancestors), and k_{o}=r_{t_{o}} is uniform by H_{1} ;

2.

a derived o\in\Phi has the block r_{t_{o}} in its HKDF input;

3.

a derived o\in\mathsf{Cl}(\Phi)\setminus\Phi has a parent p\in\mathsf{Cl}(\Phi) created earlier, whose key is uniform by

the induction hypothesis and appears as a block of x ;

4.

a shard key mixes the key of a member in \mathsf{Cl}(\Phi) .

HKDF inputs are pairwise distinct, because the info field contains the unique tag (objects) or the unique

shard identifier and version (shards). Hence each replaced output is a random-oracle answer on a fresh input, and

H_{1} and H_{2} differ only if \mathcal{A} queries HKDF on one of these N_{K} inputs, which requires guessing a

uniform 256-bit block:

|\Pr[H_{1}]-\Pr[H_{2}]|\leq q_{H}\,N_{K}/2^{\lambda}.

### S73 · H_{3} : challenge ciphertexts become independent of b

[原文定位](https://arxiv.org/html/2611.18133v1#A1.SS0.SSS0.Px4)

In H_{2} every ciphertext that encrypts challenge content is produced under a key that is uniform, independent of

everything else, and used for exactly one encryption: an object key encrypts one object once (a Rotate

derives new keys), and a shard key encrypts one shard version once. Validity guarantees that every challenge object

is in \mathsf{Cl}(\Phi) , hence covered. In H_{3} we replace, one by one, each of the C such ciphertexts by an encryption

of 0^{|m|} under the same key. Each step is bounded by the one-time IND-CPA advantage of an adversary \mathcal{B}

that simulates the rest of the game (it samples all other keys itself), so

|\Pr[H_{2}]-\Pr[H_{3}]|\leq C\cdot\mathrm{Adv}^{\mathrm{ot\text{-}ind}}_{\mathrm{AEAD}}(\mathcal{B}).

In H_{3} the view of \mathcal{A} is independent of b and \Pr[H_{3}]=\tfrac{1}{2} . Summing the three bounds and

multiplying by two gives the theorem. \blacksquare

### S74 · On re-derivation

[原文定位](https://arxiv.org/html/2611.18133v1#A1.SS0.SSS0.Px5)

Re-derived objects are ordinary new objects whose parents are surviving objects. They

are outside the closure of past forget requests, and the theorem says nothing about them; Lemma 1 says

that, under the sound rule, their content does not depend on the forgotten sources.

### S75 · Appendix B A Standard-Model Proof

[原文定位](https://arxiv.org/html/2611.18133v1#A2)

We now remove the random oracles. Two changes are needed. First, the GGM PPRF is only known to be secure when the

punctured point is fixed in advance (selective security); we avoid exponential guessing by guessing

one forgotten ancestor per challenge object, at a polynomial cost. Second, HKDF must behave as a PRF when it

is keyed through one block of its input.

### S76 · Definition 2 (Block-keyed PRF) .

[原文定位](https://arxiv.org/html/2611.18133v1#Thmdefinition2)

For a position j , let H^{(j)}_{k}(x_{1},\dots,x_{m},\mathit{info})=\mathrm{HKDF}(x_{1}\|\cdots\|x_{j-1}\|k\|x_{j}\|\cdots\|x_{m};\ \mathit{info})

with k\in\{0,1\}^{256} . HKDF is a block-keyed PRF if, for every j , H^{(j)} is a PRF keyed by k ,

with all other blocks and the info field chosen by the distinguisher. We write

\mathrm{Adv}^{\mathrm{prf}}_{H} for the best advantage over all positions.

With an empty salt, HKDF-Extract computes \mathrm{HMAC}(0^{256},\cdot) , so the definition asks HMAC to be a PRF

when keyed through its message. This is a dual-PRF-style assumption on the underlying compression function, of the

kind studied by Bellare [35].

### S77 · Key separation

[原文定位](https://arxiv.org/html/2611.18133v1#A2.SS0.SSS0.Px1)

In the random-oracle proof, an object key may be used both to encrypt the object and to

derive its children’s keys. In the standard model we use the usual separation: the AEAD key of o is

\mathrm{HKDF}(k_{o};\ \texttt{"lf/enc"}) and only k_{o} enters the children’s derivations. This costs one HKDF call per

object; our implementation and measurements use k_{o} directly, which the random-oracle theorem covers.

### S78 · Theorem 3 (LC-FS in the standard model) .

[原文定位](https://arxiv.org/html/2611.18133v1#Thmtheorem3)

Let \mathcal{A} be a valid adversary that creates at most N objects, of which C^{\prime} are challenge objects, and

let \ell be the length of the longest path in the lineage graph and V the largest number of shard versions that

contain one object. Then there are adversaries \mathcal{B}_{1},\mathcal{B}_{2},\mathcal{B}_{3} , running in about the

time of \mathcal{A} , such that

\mathrm{Adv}^{\mathrm{lcfs}}_{\textsc{LinEra}}(\mathcal{A})\leq 2C^{\prime}N\Big(n\cdot\mathrm{Adv}^{\mathrm{prg}}_{G}(\mathcal{B}_{1})+\ell\cdot\mathrm{Adv}^{\mathrm{prf}}_{H}(\mathcal{B}_{2})\\

+(1+V)\cdot\mathrm{Adv}^{\mathrm{ot\text{-}ind}}_{\mathrm{AEAD}}(\mathcal{B}_{3})\Big).

### S79 · Proof.

[原文定位](https://arxiv.org/html/2611.18133v1#A2.SS0.SSS0.Px1.1)

Step 0: one challenge at a time. A standard hybrid over the C^{\prime} challenge objects, switching their content

from m_{0} to m_{1} one by one, reduces the game to adversaries with a single challenge object d^{\ast} , at a loss of

a factor C^{\prime} .

Step 1: guess one forgotten ancestor. Since \mathcal{A} is valid, d^{\ast}\in\mathsf{Cl}(\Phi) , so there is an object

a^{\ast}\in\Phi with a^{\ast}=d^{\ast} or a^{\ast}\in\mathsf{Anc}(d^{\ast}) , and a path a^{\ast}=u_{0}\to u_{1}\to\cdots\to u_{L}=d^{\ast}

in the lineage graph with L\leq\ell . The reduction guesses the index of a^{\ast} among the N objects that

\mathcal{A} will create, and aborts if a^{\ast} turns out not to be forgotten or not to be an ancestor of d^{\ast} .

The guess is correct with probability at least 1/N and is independent of \mathcal{A} ’s view, which costs a factor N .

Step 2: the leaf of a^{\ast} is pseudorandom. Tags are drawn by the store, so the reduction picks

x^{\ast}=t_{a^{\ast}} itself before any key exists. It obtains from the selective PPRF challenger the key punctured at

x^{\ast} and a value y^{\ast} that is either F(S,x^{\ast}) or uniform. With the punctured key it evaluates every other

tag, uses y^{\ast} for x^{\ast} , and applies the adversary’s later forget requests to the punctured key. Since

a^{\ast}\in\Phi , the key it returns at corruption is exactly the one of the real game. Selective security of GGM

reduces to the PRG with a loss of n , one hybrid per tree level

[7, 10, 9].

Step 3: the path keys are pseudorandom. With y^{\ast} uniform, k_{u_{0}} is uniform: it is y^{\ast} if u_{0} is a

source, and H^{(j)}_{y^{\ast}}(\cdot) otherwise. For i=1,\dots,L , u_{i-1} is a parent of u_{i} , so every

derivation that uses k_{u_{i-1}} is an evaluation of H^{(j)} keyed by k_{u_{i-1}} on distinct inputs (the info

field contains the child’s tag). Replacing these evaluations by a random function, one path step at a time,

makes k_{u_{i}} uniform; this costs at most \ell PRF advantages. The same argument covers the shard keys of the

versions that contain d^{\ast} , which are keyed through k_{d^{\ast}} .

Step 4: encryption. The AEAD key of d^{\ast} and the keys of the at most V shard versions that hold its

vector are now uniform and each is used once, so the 1+V ciphertexts that depend on the challenge bit can be

switched by one-time IND-CPA.

Collecting the factors C^{\prime} , N and the factor 2 that turns probabilities into advantages gives the bound.

∎

The loss C^{\prime}N\ell is polynomial. For the random 32-bit tags of our implementation, the store must also avoid tag

collisions, which it does by rejection; a deployment that expects more than 2^{20} objects per key should use

64-bit tags, which only lengthens the GGM paths ( n=64 ).
