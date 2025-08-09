
#!/usr/bin/env python3
"""
Generate test wallets and API key for MCP server testing
"""
from utils.wallet import WalletManager

def main():
    wallet_manager = WalletManager()
    
    # Generate API key
    api_key = wallet_manager.generate_api_key()
    print(f"Generated API Key: {api_key}")
    
    # Generate test wallets
    print("\n=== Generated Test Wallets ===")
    
    # Ethereum wallet
    eth_wallet = wallet_manager.generate_ethereum_wallet()
    if eth_wallet:
        print(f"Ethereum Wallet: {eth_wallet['address']}")
        print(f"Private Key: {eth_wallet['private_key']}")
    
    # Solana wallet  
    sol_wallet = wallet_manager.generate_solana_wallet()
    if sol_wallet:
        print(f"Solana Wallet: {sol_wallet['address']}")
        print(f"Private Key: {sol_wallet['private_key']}")

if __name__ == "__main__":
    main()
