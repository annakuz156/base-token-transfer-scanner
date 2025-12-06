from web3 import Web3
import sqlite3
import time

RPC = "https://mainnet.base.org"
w3 = Web3(Web3.HTTPProvider(RPC))

conn = sqlite3.connect("transfers.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS transfers (
    block INTEGER,
    txhash TEXT,
    sender TEXT,
    receiver TEXT,
    token TEXT,
    amount TEXT
)
""")

transfer_event = w3.keccak(text="Transfer(address,address,uint256)").hex()
last = w3.eth.block_number

while True:
    try:
        block = w3.eth.get_block(last, full_transactions=True)
        for tx in block.transactions:
            receipt = w3.eth.get_transaction_receipt(tx.hash)
            for log in receipt.logs:
                if log.topics and log.topics[0].hex() == transfer_event:
                    from_addr = "0x" + log.topics[1].hex()[26:]
                    to_addr = "0x" + log.topics[2].hex()[26:]
                    amount = int(log.data, 16)
                    cur.execute(
                        "INSERT INTO transfers VALUES (?, ?, ?, ?, ?, ?)",
                        (block.number, tx.hash.hex(), from_addr, to_addr, log.address, str(amount))
                    )
        conn.commit()
        last += 1
    except:
        time.sleep(1)
