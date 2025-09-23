import re
from typing import List, Dict, Set
import logging

logger = logging.getLogger(__name__)


class TopicClassifier:
    """
    Rule-based topic classifier for crypto content.
    Can be enhanced with LLM integration later.
    """

    def __init__(self):
        self.topic_patterns = {
            "Bitcoin": [
                r"\bbitcoin\b", r"\bbtc\b", r"\bsatoshi\b", r"\blightning network\b",
                r"\btaproot\b", r"\bordinals\b", r"\bhalving\b"
            ],
            "Ethereum": [
                r"\bethereum\b", r"\beth\b", r"\bvitalik\b", r"\bmerge\b",
                r"\beip-\d+\b", r"\bsolidity\b", r"\bsharding\b", r"\bevm\b"
            ],
            "DeFi": [
                r"\bdefi\b", r"\bdecentralized finance\b", r"\buniswap\b",
                r"\baave\b", r"\bcompound\b", r"\byield farming\b", r"\bliquidity\b",
                r"\bamm\b", r"\btvl\b", r"\blending protocol\b"
            ],
            "NFTs": [
                r"\bnft\b", r"\bnfts\b", r"\bnon-fungible\b", r"\bopensea\b",
                r"\bbored ape\b", r"\bcryptopunk\b", r"\bart blocks\b", r"\berc-721\b"
            ],
            "Layer 2": [
                r"\blayer 2\b", r"\bl2\b", r"\boptimism\b", r"\barbitrum\b",
                r"\bpolygon\b", r"\bmatic\b", r"\bzk-rollup\b", r"\boptimistic rollup\b"
            ],
            "Regulation": [
                r"\bsec\b", r"\bgensler\b", r"\bregulation\b", r"\bcompliance\b",
                r"\blawsuit\b", r"\bpolicy\b", r"\bcftc\b", r"\bmica\b", r"\btax\b"
            ],
            "Stablecoins": [
                r"\bstablecoin\b", r"\busdt\b", r"\busdc\b", r"\bdai\b",
                r"\btether\b", r"\bcircle\b", r"\balgorithmic stable\b", r"\bbusd\b"
            ],
            "Exchange": [
                r"\bbinance\b", r"\bcoinbase\b", r"\bftx\b", r"\bkraken\b",
                r"\bbybit\b", r"\bokx\b", r"\bbitfinex\b", r"\bcex\b", r"\bdex\b"
            ],
            "Mining": [
                r"\bmining\b", r"\bminer\b", r"\bhash rate\b", r"\bhashrate\b",
                r"\basic\b", r"\bproof of work\b", r"\bpow\b", r"\bmining pool\b"
            ],
            "Security": [
                r"\bhack\b", r"\bexploit\b", r"\bvulnerability\b", r"\baudit\b",
                r"\brug pull\b", r"\bscam\b", r"\bphishing\b", r"\bbreach\b"
            ],
            "Web3": [
                r"\bweb3\b", r"\bweb 3\b", r"\bdapp\b", r"\bdapps\b",
                r"\bdecentralized app\b", r"\bmetamask\b", r"\bwallet\b", r"\bens\b"
            ],
            "Metaverse": [
                r"\bmetaverse\b", r"\bvirtual world\b", r"\bdecentraland\b",
                r"\bsandbox\b", r"\baxie\b", r"\bvr\b", r"\bar\b", r"\bavatar\b"
            ],
            "Gaming": [
                r"\bgamefi\b", r"\bplay to earn\b", r"\bp2e\b", r"\bgaming\b",
                r"\bgame token\b", r"\bguild\b", r"\baxie infinity\b"
            ],
            "Infrastructure": [
                r"\binfrastructure\b", r"\bnode\b", r"\bvalidator\b", r"\bconsensus\b",
                r"\bblockchain\b", r"\bprotocol\b", r"\binteroperability\b", r"\bbridge\b"
            ],
            "Institutional": [
                r"\binstitutional\b", r"\betf\b", r"\bgrayscale\b", r"\bmicrostrategy\b",
                r"\btesla\b", r"\bsaylor\b", r"\bblackrock\b", r"\bfidelity\b"
            ]
        }

        self.compiled_patterns = {}
        for topic, patterns in self.topic_patterns.items():
            self.compiled_patterns[topic] = [
                re.compile(pattern, re.IGNORECASE) for pattern in patterns
            ]

    def classify_text(self, text: str) -> List[str]:
        """
        Classify text into topics based on keyword patterns.
        Returns list of matched topics.
        """
        if not text:
            return []

        topics = set()
        text_lower = text.lower()

        for topic, patterns in self.compiled_patterns.items():
            for pattern in patterns:
                if pattern.search(text_lower):
                    topics.add(topic)
                    break

        return list(topics)

    def classify_article(self, article: Dict) -> List[str]:
        """
        Classify an article based on title and summary.
        """
        combined_text = f"{article.get('title', '')} {article.get('summary', '')}"
        topics = self.classify_text(combined_text)

        if not topics:
            logger.debug(f"No topics found for article: {article.get('title', '')[:50]}")

        return topics

    def get_topic_scores(self, text: str) -> Dict[str, float]:
        """
        Get confidence scores for each topic (based on match count).
        """
        if not text:
            return {}

        scores = {}
        text_lower = text.lower()

        for topic, patterns in self.compiled_patterns.items():
            match_count = 0
            for pattern in patterns:
                matches = pattern.findall(text_lower)
                match_count += len(matches)

            if match_count > 0:
                scores[topic] = min(1.0, match_count / 10.0)

        return scores

    def get_dominant_topic(self, text: str) -> str:
        """
        Get the most relevant topic for a piece of text.
        """
        scores = self.get_topic_scores(text)
        if not scores:
            return "General"

        return max(scores, key=scores.get)