# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }

from genlayer import *

import json
import typing


class MemeCoinSurvivalIndex(gl.Contract):
    # Single TreeMap — keys are prefixed strings:
    #   "owner"           -> contract owner address (str)
    #   "coin:{ticker}"   -> JSON string of survival assessment
    state: TreeMap[str, str]

    def __init__(self):
        self.state = TreeMap()
        self.state["owner"] = str(gl.message.sender_address)

    # ── helpers ────────────────────────────────────────────────────────

    def _coin_key(self, ticker: str) -> str:
        return "coin:" + ticker.upper()

    def _coin_exists(self, ticker: str) -> bool:
        return self._coin_key(ticker) in self.state

    # ── write methods ──────────────────────────────────────────────────

    @gl.public.write
    def update_survival_score(
        self,
        ticker: str,
        website_url: str,
        twitter_handle: str,
    ) -> typing.Any:
        """
        Fetches live web signals for a meme coin and runs multi-node LLM
        consensus to produce a survival score and vibe summary stored on-chain.

        Args:
            ticker:          Token ticker symbol (e.g. "DOGE", "PEPE", "SHIB").
            website_url:     Official project website or social page URL.
            twitter_handle:  Twitter/X handle (e.g. "@dogecoin").

        Returns:
            Success message with the consensus survival score.
        """
        t   = ticker.upper()
        url = website_url
        twt = twitter_handle

        def evaluate_meme_health() -> typing.Any:
            try:
                web_content = gl.nondet.web.render(url, mode="text")[:3000]
            except Exception:
                web_content = "Website content unavailable."

            prompt = f"""
You are an expert analyst of cryptocurrency meme coin communities and projects.
Analyze the following live data for the meme coin token ${t}.

Website content sample:
{web_content}

Twitter/X handle to assess: {twt}

Evaluate the token's long-term survival probability based on:
1. Community activity and engagement signals
2. Development activity and project legitimacy
3. Social sentiment — authentic vs bot-manipulated
4. Overall cultural momentum and meme staying power

Respond with the following JSON format:
{{
    "survival_score": int,   // 0-100, higher = more likely to survive long-term
    "vibe_summary": str,     // one sentence qualitative analysis of community health
    "risk_level": str        // "Low", "Medium", or "High"
}}
It is mandatory that you respond only using the JSON format above,
nothing else. Don't include any other words or characters,
your output must be only JSON without any formatting prefix or suffix.
This result should be perfectly parsable by a JSON parser without errors.
"""
            result = (
                gl.nondet.exec_prompt(prompt)
                .replace("```json", "")
                .replace("```", "")
            )
            print(result)
            return json.loads(result)

        assessment = gl.eq_principle.strict_eq(evaluate_meme_health)

        score = int(assessment.get("survival_score", 0))
        vibe  = assessment.get("vibe_summary", "")
        risk  = assessment.get("risk_level", "High")

        record = json.dumps({
            "ticker":         t,
            "survival_score": score,
            "vibe_summary":   vibe,
            "risk_level":     risk,
            "website_url":    url,
            "twitter_handle": twt,
        })

        self.state[self._coin_key(t)] = record

        return (
            "Successfully indexed $"
            + t
            + " with survival score "
            + str(score)
            + "/100. Risk: "
            + risk
            + ". Vibe: "
            + vibe
        )

    @gl.public.write
    def remove_coin(self, ticker: str) -> typing.Any:
        """
        Admin-only: remove a coin from the index.

        Args:
            ticker: Token ticker to remove.
        """
        if str(gl.message.sender_address) != self.state["owner"]:
            raise Exception("Only the contract owner can remove coins.")

        t = ticker.upper()
        if not self._coin_exists(t):
            raise Exception("Coin " + t + " not found in index.")

        del self.state[self._coin_key(t)]
        return "Removed $" + t + " from the survival index."

    # ── view methods ───────────────────────────────────────────────────

    @gl.public.view
    def get_token_rating(self, ticker: str) -> str:
        """Returns survival score, risk level, and vibe summary for a token."""
        t = ticker.upper()
        if not self._coin_exists(t):
            return "Token " + t + " has not been rated yet."
        data = json.loads(self.state[self._coin_key(t)])
        return (
            "Token: $" + t
            + " | Score: "  + str(data["survival_score"]) + "/100"
            + " | Risk: "   + data["risk_level"]
            + " | Vibe: "   + data["vibe_summary"]
        )

    @gl.public.view
    def get_token_full(self, ticker: str) -> str:
        """Returns the full JSON record for a token."""
        t = ticker.upper()
        if not self._coin_exists(t):
            return '{"error": "Token not found."}'
        return self.state[self._coin_key(t)]

    @gl.public.view
    def get_owner(self) -> str:
        """Returns the contract owner address."""
        return self.state["owner"]
