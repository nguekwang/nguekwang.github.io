---
paths:
  - "data/blog/**"
---

# Post templates

How a new blog post is built. The file format (front matter holding only `title` and `genre`, CommonMark body, where the file goes) is in `data.md`. Write every new post in English, like every other post; posts are not translated (see `data.md`).

A post is one of two kinds:

- **Introductory post**: broad and shallow. It opens a topic for a reader who does not know it yet, and links to the general posts that go deeper.
- **General post**: narrow and deep. It covers one part of an introductory post in detail and links back to it.

One introductory post has several general posts.

## For both kinds

- No step-by-step how-to (lists of commands or clicks).
- Headings say what the section says, not its role: write the conclusion itself, not "Conclusion".
- The conclusion and the background are written as a pyramid: conclusion first, then its reasons, then the evidence for each reason.
- Every fact that is not common knowledge has a source under "Sources".
- Links to other posts are relative: `../<slug>/`.

## Introductory post

- Build the post around one well-chosen metaphor.

```markdown
---
title: <A title that says what the post is about>
genre: <one of blog_genres in data/site.yaml>
---

<Opening: one or two sentences that catch the reader's interest.>

<Why read this: what the reader gains from this post.>

## <The conclusion, said in one sentence>

<Conclusion, then reasons, then evidence.>

## <The background, as a heading that says what it is>

<The reasons and evidence behind the conclusion, from the top down.>

## <A wider view, as a heading that says what it is>

<Where this topic leads: how it connects to other fields and questions.>

## Read more

- [<Title of a general post>](../<slug>/)
- [<Title of a general post>](../<slug>/)

## Sources

- [<Name of the source>](URL)
```

## General post

- No metaphors. Say exactly what happens: on which server, with which function, command or algorithm, split into input, processing and output. When a technical term is itself a metaphor, write the term followed by what it concretely means.

```markdown
---
title: <A title that says what the post is about>
genre: <one of blog_genres in data/site.yaml>
---

This post covers <which part> of [<Title of the introductory post>](../<slug>/) in detail.

## <The conclusion, said in one sentence>

<Conclusion, then reasons, then evidence.>

## <How it works, as a heading that says what it is>

<Where it runs and with what, split into input, processing and output.>

## Sources

- [<Name of the source>](URL)
```
