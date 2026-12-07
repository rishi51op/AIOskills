---
name: blockchain-web3
description: blockchain web3 solidity smart contracts ethereum evm foundry hardhat wallet ethers viem gas audit
---
# Blockchain Web3

## Workflow
1. Specify contract state machine, invariants, and access controls.
2. write minimal audited-pattern contracts.
3. test thoroughly with unit and fuzz tests on local/testnet.
4. check reentrancy, overflow, and gas costs.
5. verify frontend wallet flows.

## When to Use
- Writing, testing, or reviewing EVM/Solidity smart contracts and Web3 dApp integrations
- Debugging RPC calls, ABI encoding, wallet signing, or gas estimation

## Core Practices & Standards
- Follow Checks-Effects-Interactions, use vetted standard libraries (e.g., OpenZeppelin), and enforce strict access control.
- Write invariant/fuzz tests covering edge balances, zero addresses, and malicious callbacks before any testnet deploy.
- Never commit private keys or seed phrases; treat mainnet deployments as irreversible.

## Deliverables & Verification Checklist
- [ ] Unit, edge-case, and fuzz tests pass on local chain
- [ ] Reentrancy, privilege escalation, and front-running risks reviewed
- [ ] Private keys excluded and testnet verification completed

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `solidity smart contract foundry skill`
- `web3 dapp security skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.
