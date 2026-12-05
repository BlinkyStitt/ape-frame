from unittest.mock import PropertyMock, patch

import pytest
from eth_account.messages import encode_defunct

from ape_frame.accounts import FrameAccount

SIGNATURE = bytes(range(64)) + b"\x1b"


@pytest.mark.parametrize("rpc_signature", [SIGNATURE, "0x" + SIGNATURE.hex()])
def test_sign_message_decodes_rpc_signature(rpc_signature):
    with patch.object(FrameAccount, "web3", new_callable=PropertyMock) as web3:
        web3.return_value.eth.accounts = ["0x0000000000000000000000000000000000000000"]
        web3.return_value.eth.sign.return_value = rpc_signature
        signature = FrameAccount().sign_message(encode_defunct(text="test message"))

    assert signature is not None
    assert (signature.v, signature.r, signature.s) == (27, SIGNATURE[:32], SIGNATURE[32:64])
