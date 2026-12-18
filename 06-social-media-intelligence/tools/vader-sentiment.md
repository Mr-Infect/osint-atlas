# Tool Guide: VADER Sentiment Analysis

- **Official Documentation:** https://pypi.org/project/vaderSentiment/
- **License:** MIT License (Hutto & Gilbert, ICWSM 2014) | **Last Verified:** `2026-12-17`
- **Associated Module & Labs:** Module 06 (`06-08`)

## 1. Purpose & Architecture
`vaderSentiment` is a lightweight deterministic rule + lexicon sentiment scorer calibrated specifically for short English social media text (`pos`, `neu`, `neg`, and normalized `compound` $\in [-1.0, +1.0]$). It runs instantaneously offline with zero GPU requirements.

## 2. Severe Analytical Limitations & When NOT to Use
1. **English-Only**: Non-English text scores near `0.0` (`Neutral`) silently—creating false neutrality bias across multilingual feeds!
2. **Blind to Sarcasm & Domain Context**: `"Oh brilliant, 4 hours stranded—best service ever!!"` outputs positive `compound`, while cybersecurity breach advisories score deeply negative solely from technical terms (`breach`, `ransomware`, `exposed`).
3. **When NOT to use**: Never present automated VADER distributions as verified public opinion without language filtering and human validation against a stratified post sample (`06-08`).
