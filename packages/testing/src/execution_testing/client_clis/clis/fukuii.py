"""Fukuii execution client exception mapper."""

from typing import ClassVar, Dict

from execution_testing.exceptions import (
    BlockException,
    ExceptionBase,
    ExceptionMapper,
    TransactionException,
)


class FukuiiExceptionMapper(ExceptionMapper):
    """
    Translate between EEST exceptions and error strings returned by Fukuii.

    Most of Fukuii's rejection messages start with the EEST name followed by
    a colon, for example `NONCE_MISMATCH_TOO_LOW: Got tx nonce 4 but sender
    in mpt is: 5`, so the mapping keys on that prefix. Transaction syntax
    errors arrive wrapped, as `TransactionSyntaxError(<reason>)`.

    The Engine API validates a payload's header itself, with its own wording
    (`gas limit below minimum`, `invalid timestamp`, `invalid block number`,
    `invalid gas limit change`). Its chain import uses the header validator's
    wording (`INVALID_GAS_LIMIT:`, `TIMESTAMP_OLDER_THAN_PARENT:`, ...).
    Both are mapped.
    """

    mapping_substring: ClassVar[Dict[ExceptionBase, str]] = {
        TransactionException.SENDER_NOT_EOA: "SENDER_NOT_EOA: ",
        TransactionException.NONCE_MISMATCH_TOO_LOW: (
            "NONCE_MISMATCH_TOO_LOW: "
        ),
        TransactionException.NONCE_MISMATCH_TOO_HIGH: (
            "NONCE_MISMATCH_TOO_HIGH: "
        ),
        TransactionException.NONCE_IS_MAX: "EIP-2681: nonce ",
        TransactionException.INVALID_CHAINID: "INVALID_CHAINID: ",
        TransactionException.INTRINSIC_GAS_TOO_LOW: "INTRINSIC_GAS_TOO_LOW: ",
        TransactionException.INTRINSIC_GAS_BELOW_FLOOR_GAS_COST: (
            "INTRINSIC_GAS_BELOW_FLOOR_GAS_COST: "
        ),
        TransactionException.INSUFFICIENT_ACCOUNT_FUNDS: (
            "INSUFFICIENT_ACCOUNT_FUNDS: "
        ),
        TransactionException.INSUFFICIENT_MAX_FEE_PER_GAS: (
            "INSUFFICIENT_MAX_FEE_PER_GAS: "
        ),
        TransactionException.INSUFFICIENT_MAX_FEE_PER_BLOB_GAS: (
            "FEE_CAP_LESS_THAN_BLOB_BASE_FEE: "
        ),
        TransactionException.INITCODE_SIZE_EXCEEDED: (
            "INITCODE_SIZE_EXCEEDED: "
        ),
        # EIP-7825's per-transaction gas cap.
        TransactionException.GAS_LIMIT_EXCEEDS_MAXIMUM: (
            "GAS_LIMIT_EXCEEDS_MAXIMUM_GAS_LIMIT: "
        ),
        TransactionException.INVALID_SIGNATURE_VRS: (
            "TransactionSignatureError"
        ),
        TransactionException.TYPE_1_TX_PRE_FORK: "TYPE_1_TX_NOT_SUPPORTED: ",
        TransactionException.TYPE_2_TX_PRE_FORK: "TYPE_2_TX_NOT_SUPPORTED: ",
        TransactionException.TYPE_3_TX_PRE_FORK: "TYPE_3_TX_NOT_SUPPORTED: ",
        TransactionException.TYPE_4_TX_PRE_FORK: "TYPE_4_TX_NOT_SUPPORTED: ",
        TransactionException.TYPE_3_TX_ZERO_BLOBS: "TYPE_3_TX_ZERO_BLOBS: ",
        TransactionException.TYPE_3_TX_BLOB_COUNT_EXCEEDED: (
            "TYPE_3_TX_BLOB_COUNT_EXCEEDED: "
        ),
        TransactionException.TYPE_3_TX_INVALID_BLOB_VERSIONED_HASH: (
            "TYPE_3_TX_INVALID_BLOB_VERSIONED_HASH: "
        ),
        TransactionException.TYPE_3_TX_MAX_BLOB_GAS_ALLOWANCE_EXCEEDED: (
            "TYPE_3_TX_MAX_BLOB_GAS_ALLOWANCE_EXCEEDED: "
        ),
        TransactionException.TYPE_3_TX_WITH_FULL_BLOBS: (
            "TYPE_3_TX_WITH_FULL_BLOBS: "
        ),
        TransactionException.TYPE_4_EMPTY_AUTHORIZATION_LIST: (
            "TYPE_4_EMPTY_AUTHORIZATION_LIST: "
        ),
        # A frame transaction that fails while its frames run.
        TransactionException.TYPE_6_INVALID_FRAME_EXECUTION: (
            "invalid frame transaction: "
        ),
        BlockException.INCORRECT_BLOB_GAS_USED: "INCORRECT_BLOB_GAS_USED: ",
        BlockException.INCORRECT_EXCESS_BLOB_GAS: (
            "INCORRECT_EXCESS_BLOB_GAS: "
        ),
        BlockException.INVALID_VERSIONED_HASHES: "INVALID_VERSIONED_HASHES",
        BlockException.INVALID_REQUESTS: "INVALID_REQUESTS: ",
        BlockException.INVALID_DEPOSIT_EVENT_LAYOUT: (
            "INVALID_DEPOSIT_EVENT_LAYOUT: "
        ),
        BlockException.SYSTEM_CONTRACT_CALL_FAILED: (
            "SYSTEM_CONTRACT_CALL_FAILED: "
        ),
        BlockException.INVALID_BLOCK_HASH: "block hash mismatch",
        BlockException.INVALID_BLOCK_ACCESS_LIST: (
            "INVALID_BLOCK_ACCESS_LIST: "
        ),
        BlockException.BLOCK_ACCESS_LIST_GAS_LIMIT_EXCEEDED: (
            "BLOCK_ACCESS_LIST_GAS_LIMIT_EXCEEDED: "
        ),
        BlockException.INVALID_GAS_USED: "Block has invalid gas used",
        BlockException.INVALID_STATE_ROOT: (
            "Block has invalid state root hash"
        ),
        BlockException.INVALID_RECEIPTS_ROOT: "BlockReceiptsHashError",
        BlockException.INVALID_LOG_BLOOM: "BlockLogBloomError",
        # Chain import only: the Engine API derives these roots from the
        # payload, so a wrong one shows as `block hash mismatch` there.
        BlockException.INVALID_TRANSACTIONS_ROOT: "BlockTransactionsHashError",
        BlockException.INVALID_UNCLES_HASH: "BlockOmmersHashError",
        BlockException.INVALID_WITHDRAWALS_ROOT: "BlockWithdrawalsRootError",
        BlockException.INVALID_DIFFICULTY: "HeaderDifficultyError",
        BlockException.UNKNOWN_PARENT: "UNKNOWN_PARENT: ",
        BlockException.EXTRA_DATA_TOO_BIG: "EXTRA_DATA_TOO_BIG: ",
        BlockException.INVALID_GAS_USED_ABOVE_LIMIT: (
            "GAS_USED_EXCEEDS_GAS_LIMIT: "
        ),
    }
    mapping_regex: ClassVar[Dict[ExceptionBase, str]] = {
        TransactionException.PRIORITY_GREATER_THAN_MAX_FEE_PER_GAS: (
            r"maxPriorityFeePerGas \(\d+\) > maxFeePerGas \(\d+\)"
        ),
        # Before and after Amsterdam: the second form is EIP-8037's
        # execution or state gas reservation against the block.
        TransactionException.GAS_ALLOWANCE_EXCEEDED: (
            r"GAS_LIMIT_EXCEEDS_BLOCK_GAS_LIMIT: |"
            r"(?<![A-Z_])GAS_ALLOWANCE_EXCEEDED: "
        ),
        # A blob or set-code transaction without a `to` fails to decode:
        # the payload's transaction list does not say which type it was.
        TransactionException.TYPE_3_TX_CONTRACT_CREATION: (
            r"TYPE_3_TX_CONTRACT_CREATION: |"
            r"Cannot decode transaction to: must be 20 bytes, got 0"
        ),
        TransactionException.TYPE_4_TX_CONTRACT_CREATION: (
            r"Cannot decode transaction to: must be 20 bytes, got 0"
        ),
        BlockException.BLOB_GAS_USED_ABOVE_LIMIT: (
            r"blobGasUsed \d+ exceeds max \d+"
        ),
        BlockException.SYSTEM_CONTRACT_EMPTY: (
            r"SYSTEM_CONTRACT_EMPTY: |empty system contract: no code at"
        ),
        BlockException.RLP_BLOCK_LIMIT_EXCEEDED: (
            r"RLP_BLOCK_LIMIT_EXCEEDED: |BlockRLPSizeError\("
        ),
        BlockException.INVALID_BAL_HASH: (
            r"INVALID_BLOCK_ACCESS_LIST: header blockAccessListHash"
        ),
        # Engine API spellings, then the chain import's.
        BlockException.INVALID_BASEFEE_PER_GAS: (
            r"INVALID_BASEFEE_PER_GAS: |INVALID_BASE_FEE_PER_GAS: "
        ),
        BlockException.INVALID_GASLIMIT: (
            r"gas limit below minimum: \d+ < \d+|"
            r"invalid gas limit change: |INVALID_GAS_LIMIT: "
        ),
        BlockException.INVALID_BLOCK_NUMBER: (
            r"invalid block number: expected \d+ got \d+|"
            r"INVALID_BLOCK_NUMBER: "
        ),
        BlockException.INVALID_BLOCK_TIMESTAMP_OLDER_THAN_PARENT: (
            r"invalid timestamp: \d+ <= parent \d+|"
            r"TIMESTAMP_OLDER_THAN_PARENT: "
        ),
    }
