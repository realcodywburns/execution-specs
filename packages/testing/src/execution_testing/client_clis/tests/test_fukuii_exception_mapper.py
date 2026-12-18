"""Tests for FukuiiExceptionMapper."""

from typing import List, Tuple

import pytest

from execution_testing.client_clis.clis.fukuii import FukuiiExceptionMapper
from execution_testing.exceptions import (
    BlockException,
    ExceptionBase,
    TransactionException,
    UndefinedException,
)

# Verbatim validationError strings Fukuii returned from engine_newPayload in
# a consume-engine run, each with the exception the fixture expected.
MESSAGES: List[Tuple[str, ExceptionBase]] = [
    (
        "TYPE_3_TX_MAX_BLOB_GAS_ALLOWANCE_EXCEEDED: blob gas used 1310720 "
        "exceeds maximum allowance 1179648",
        TransactionException.TYPE_3_TX_MAX_BLOB_GAS_ALLOWANCE_EXCEEDED,
    ),
    (
        "invalid transaction 0: TYPE_3_TX_WITH_FULL_BLOBS: unexpected blob "
        "sidecar (network form) in a payload transaction",
        TransactionException.TYPE_3_TX_WITH_FULL_BLOBS,
    ),
    (
        "NONCE_MISMATCH_TOO_LOW: Got tx nonce 4 but sender in mpt is: 5",
        TransactionException.NONCE_MISMATCH_TOO_LOW,
    ),
    (
        "NONCE_MISMATCH_TOO_HIGH: Got tx nonce 6 but sender in mpt is: 5",
        TransactionException.NONCE_MISMATCH_TOO_HIGH,
    ),
    (
        "TransactionSyntaxError(EIP-2681: nonce 18446744073709551615 "
        ">= 2^64-1)",
        TransactionException.NONCE_IS_MAX,
    ),
    (
        "SENDER_NOT_EOA: sender not an eoa: address "
        "0xdeb886292e2d737ad60fd50cb0caa433e1184c7f, len(code): 5",
        TransactionException.SENDER_NOT_EOA,
    ),
    (
        "INSUFFICIENT_ACCOUNT_FUNDS: upfrontcost (1000000100) > "
        "sender balance (1000000000)",
        TransactionException.INSUFFICIENT_ACCOUNT_FUNDS,
    ),
    (
        "INTRINSIC_GAS_TOO_LOW: Tx gas limit (27795) < tx intrinsic gas "
        "(27796)",
        TransactionException.INTRINSIC_GAS_TOO_LOW,
    ),
    (
        "INTRINSIC_GAS_BELOW_FLOOR_GAS_COST: Tx gas limit (21159) < "
        "calldata floor gas (21160)",
        TransactionException.INTRINSIC_GAS_BELOW_FLOOR_GAS_COST,
    ),
    (
        "INITCODE_SIZE_EXCEEDED: initcode size (49153) exceeds maximum "
        "(49152)",
        TransactionException.INITCODE_SIZE_EXCEEDED,
    ),
    (
        "GAS_LIMIT_EXCEEDS_BLOCK_GAS_LIMIT: Tx gas limit (90000) + gas "
        "accum (0) > block gas limit (80000)",
        TransactionException.GAS_ALLOWANCE_EXCEEDED,
    ),
    (
        "TransactionSyntaxError(INSUFFICIENT_MAX_FEE_PER_GAS: gasPrice (1) "
        "< baseFee (7))",
        TransactionException.INSUFFICIENT_MAX_FEE_PER_GAS,
    ),
    (
        "TransactionSyntaxError(INSUFFICIENT_MAX_FEE_PER_GAS: maxFeePerGas "
        "(999) < baseFee (1000))",
        TransactionException.INSUFFICIENT_MAX_FEE_PER_GAS,
    ),
    (
        "TransactionSyntaxError(maxPriorityFeePerGas (1001) > maxFeePerGas "
        "(1000))",
        TransactionException.PRIORITY_GREATER_THAN_MAX_FEE_PER_GAS,
    ),
    (
        "FEE_CAP_LESS_THAN_BLOB_BASE_FEE: maxFeePerBlobGas (1) < "
        "blobBaseFee (2)",
        TransactionException.INSUFFICIENT_MAX_FEE_PER_BLOB_GAS,
    ),
    (
        "TransactionSyntaxError(TYPE_3_TX_ZERO_BLOBS: blob transaction "
        "missing blob hashes)",
        TransactionException.TYPE_3_TX_ZERO_BLOBS,
    ),
    (
        "TransactionSyntaxError(TYPE_3_TX_INVALID_BLOB_VERSIONED_HASH: "
        "blob 1 has invalid hash version)",
        TransactionException.TYPE_3_TX_INVALID_BLOB_VERSIONED_HASH,
    ),
    (
        "TransactionSyntaxError(TYPE_3_TX_NOT_SUPPORTED: blob transactions "
        "require Cancun activation (not enabled on this network))",
        TransactionException.TYPE_3_TX_PRE_FORK,
    ),
    (
        "TransactionSyntaxError(TYPE_4_TX_NOT_SUPPORTED: EIP-7702 set-code "
        "transactions require Prague activation)",
        TransactionException.TYPE_4_TX_PRE_FORK,
    ),
    (
        "invalid transaction 0: Cannot decode transaction to: must be 20 "
        "bytes, got 0",
        TransactionException.TYPE_3_TX_CONTRACT_CREATION,
    ),
    (
        "invalid transaction 0: Cannot decode transaction to: must be 20 "
        "bytes, got 0",
        TransactionException.TYPE_4_TX_CONTRACT_CREATION,
    ),
    (
        "invalid frame transaction: VERIFY frame 0 failed",
        TransactionException.TYPE_6_INVALID_FRAME_EXECUTION,
    ),
    (
        "invalid frame transaction: no frame approved payment",
        TransactionException.TYPE_6_INVALID_FRAME_EXECUTION,
    ),
    (
        "invalid frame transaction: frame 1: SENDER frame before execution "
        "approval",
        TransactionException.TYPE_6_INVALID_FRAME_EXECUTION,
    ),
    ("block hash mismatch", BlockException.INVALID_BLOCK_HASH),
    ("gas limit below minimum: 0 < 5000", BlockException.INVALID_GASLIMIT),
    (
        "INVALID_BASEFEE_PER_GAS: invalid baseFee: have 1, want 7, "
        "parentBaseFee 7, parentGasUsed 0",
        BlockException.INVALID_BASEFEE_PER_GAS,
    ),
    (
        "INCORRECT_BLOB_GAS_USED: expected 0 got 1048576",
        BlockException.INCORRECT_BLOB_GAS_USED,
    ),
    (
        "INCORRECT_EXCESS_BLOB_GAS: expected 1441792 got 1835008",
        BlockException.INCORRECT_EXCESS_BLOB_GAS,
    ),
    (
        "INVALID_REQUESTS: header requestsHash Some(8429e10ef49ee4bd3303faaa"
        "4ff315200b614aea60604fcd8d4b53bfddbfbce8) != e3b0c44298fc1c149afbf4c"
        "8996fb92427ae41e4649b934ca495991b7852b855 computed from 0 executed "
        "request(s)",
        BlockException.INVALID_REQUESTS,
    ),
    (
        "INVALID_DEPOSIT_EVENT_LAYOUT: deposit event data length 577 != 576",
        BlockException.INVALID_DEPOSIT_EVENT_LAYOUT,
    ),
    (
        "INVALID_DEPOSIT_EVENT_LAYOUT: field 2 offset 0 != 320",
        BlockException.INVALID_DEPOSIT_EVENT_LAYOUT,
    ),
    (
        "SYSTEM_CONTRACT_EMPTY: no code at system contract "
        "0x00000961ef480eb55e80d19ad83579a64c007002",
        BlockException.SYSTEM_CONTRACT_EMPTY,
    ),
    (
        "SYSTEM_CONTRACT_CALL_FAILED: system call to "
        "0x00000961ef480eb55e80d19ad83579a64c007002 failed: RevertOccurs",
        BlockException.SYSTEM_CONTRACT_CALL_FAILED,
    ),
    (
        "BLOCK_ACCESS_LIST_GAS_LIMIT_EXCEEDED: 71 items exceed the limit of "
        "70 (block gas limit 141999 / 2000)",
        BlockException.BLOCK_ACCESS_LIST_GAS_LIMIT_EXCEEDED,
    ),
    (
        "Block has invalid gas used, expected 75000 but got 90000",
        BlockException.INVALID_GAS_USED,
    ),
]


def exceptions_for(message: str) -> List[ExceptionBase]:
    """Return what the mapper reports for a Fukuii message."""
    found = FukuiiExceptionMapper().message_to_exception(message)
    assert not isinstance(found, UndefinedException), message
    return found


@pytest.mark.parametrize(
    "message, expected",
    MESSAGES,
    ids=[f"{e}-{m[:40]}" for m, e in MESSAGES],
)
def test_message_maps_to_expected(
    message: str, expected: ExceptionBase
) -> None:
    """Each Fukuii message maps to the exception its fixture expected."""
    assert expected in exceptions_for(message)


@pytest.mark.parametrize(
    "message, other",
    [
        (
            "INTRINSIC_GAS_TOO_LOW: Tx gas limit (27795) < tx intrinsic gas "
            "(27796)",
            TransactionException.INTRINSIC_GAS_BELOW_FLOOR_GAS_COST,
        ),
        (
            "INTRINSIC_GAS_BELOW_FLOOR_GAS_COST: Tx gas limit (21159) < "
            "calldata floor gas (21160)",
            TransactionException.INTRINSIC_GAS_TOO_LOW,
        ),
        (
            "TransactionSyntaxError(INSUFFICIENT_MAX_FEE_PER_GAS: gasPrice "
            "(1) < baseFee (7))",
            TransactionException.GAS_ALLOWANCE_EXCEEDED,
        ),
        (
            "Block has invalid gas used, expected 75000 but got 90000",
            TransactionException.TYPE_3_TX_MAX_BLOB_GAS_ALLOWANCE_EXCEEDED,
        ),
        (
            "TYPE_3_TX_MAX_BLOB_GAS_ALLOWANCE_EXCEEDED: blob gas used 917504 "
            "exceeds maximum allowance 786432",
            TransactionException.GAS_ALLOWANCE_EXCEEDED,
        ),
    ],
)
def test_neighbouring_rules_stay_apart(
    message: str, other: ExceptionBase
) -> None:
    """A message is not also read as a neighbouring rule's exception."""
    assert other not in exceptions_for(message)
