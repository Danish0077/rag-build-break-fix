"""Nova Pro generator.

Nova is served through Bedrock's Converse API, so ChatBedrockConverse is the
right class. temperature=0 keeps answers grounded and eval runs repeatable.
"""

from langchain_aws import ChatBedrockConverse

import config


def get_llm() -> ChatBedrockConverse:
    return ChatBedrockConverse(
        model=config.LLM_MODEL_ID,
        region_name=config.AWS_REGION,
        temperature=0,
    )
