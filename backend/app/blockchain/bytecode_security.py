import re
import logging
from typing import Dict, Any, List

logger = logging.getLogger("blockchain.bytecode")

# Well-known 4-byte EVM function selectors for security analysis
KNOWN_SIGNATURES = {
    # Minting & Supply Inflation
    "a0712d68": {"name": "mint(address,uint256)", "severity": "HIGH", "category": "Supply Manipulation"},
    "40c10f19": {"name": "mint(address,uint256)", "severity": "HIGH", "category": "Supply Manipulation"},
    "1249c58b": {"name": "mint()", "severity": "HIGH", "category": "Supply Manipulation"},

    # Blacklisting & Trading Freezes (Honeypot characteristics)
    "8456cb59": {"name": "pause()", "severity": "MEDIUM", "category": "Trading Freeze"},
    "485cc955": {"name": "blacklist(address)", "severity": "CRITICAL", "category": "Investor Blacklisting"},
    "f2fde38b": {"name": "transferOwnership(address)", "severity": "LOW", "category": "Governance"},

    # Fee & Tax Siphoning Controls
    "695079a4": {"name": "setTaxFeePercent(uint256)", "severity": "CRITICAL", "category": "Fee Manipulation"},
    "8a8c523c": {"name": "setFee(uint256)", "severity": "HIGH", "category": "Fee Manipulation"},
    "0c8728b7": {"name": "setSwapAndLiquifyEnabled(bool)", "severity": "LOW", "category": "Liquidity Control"},

    # Hidden Withdrawals / Backdoors
    "853828b6": {"name": "withdraw()", "severity": "MEDIUM", "category": "Balance Extraction"},
    "3ccfd60b": {"name": "withdrawEther()", "severity": "HIGH", "category": "Direct Treasury Drain"}
}

# Dangerous EVM Opcodes
DANGEROUS_OPCODES = [
    {
        "hex": "ff",
        "name": "SELFDESTRUCT",
        "severity": "CRITICAL",
        "description": "Enables the contract owner or attacker to incinerate the smart contract and unilaterally drain all remaining ETH/liquidity."
    },
    {
        "hex": "f4",
        "name": "DELEGATECALL",
        "severity": "HIGH",
        "description": "Executes external code in the current contract's context. Unrestricted usage can result in malicious storage manipulation and backdoor takeover."
    },
    {
        "hex": "f5",
        "name": "CREATE2",
        "severity": "MEDIUM",
        "description": "Deploys contracts at predetermined addresses. Can be utilized for metamorphic contract replacement (swapping code post-audit)."
    }
]

class EVMBytecodeSecurityInspector:
    """Disassembles and performs static opcode & function selector security audits on EVM bytecode."""

    def inspect_bytecode(self, bytecode_hex: str) -> Dict[str, Any]:
        """
        Analyze EVM bytecode (hex string with or without '0x' prefix).
        Returns opcode threats, detected dangerous function selectors, and security rating.
        """
        if not bytecode_hex or bytecode_hex == "0x" or len(bytecode_hex) <= 2:
            return {
                "bytecode_present": False,
                "bytecode_length_bytes": 0,
                "security_rating": "UNVERIFIED_EMPTY",
                "detected_threats": [],
                "dangerous_opcodes": [],
                "function_selectors": [],
                "summary": "No deployed on-chain bytecode detected at this address."
            }

        clean_hex = bytecode_hex.lower()
        if clean_hex.startswith("0x"):
            clean_hex = clean_hex[2:]

        byte_length = len(clean_hex) // 2
        detected_threats = []
        detected_opcodes = []
        detected_selectors = []

        # 1. Parse true executable EVM instruction stream (skipping PUSH data)
        try:
            raw_bytes = bytes.fromhex(clean_hex)
        except ValueError:
            raw_bytes = b""

        instruction_set = set()
        i = 0
        while i < len(raw_bytes):
            b = raw_bytes[i]
            instruction_set.add(b)
            if 0x60 <= b <= 0x7f:  # PUSH1 .. PUSH32
                push_len = b - 0x60 + 1
                i += push_len + 1
            else:
                i += 1

        for opcode in DANGEROUS_OPCODES:
            op_byte = int(opcode["hex"], 16)
            if op_byte in instruction_set:
                detected_opcodes.append({
                    "opcode": opcode["name"],
                    "hex": f"0x{opcode['hex'].upper()}",
                    "severity": opcode["severity"],
                    "description": opcode["description"]
                })
                detected_threats.append(f"Dangerous Opcode Detected: {opcode['name']} ({opcode['severity']})")

        # 2. Scan for Function Selectors in Dispatch Table
        for sel_hex, meta in KNOWN_SIGNATURES.items():
            # Pattern search in hex dispatch table (often preceded by PUSH4 0x63...)
            if sel_hex in clean_hex:
                detected_selectors.append({
                    "selector": f"0x{sel_hex}",
                    "name": meta["name"],
                    "severity": meta["severity"],
                    "category": meta["category"]
                })
                if meta["severity"] in ["HIGH", "CRITICAL"]:
                    detected_threats.append(f"Threat Signature: {meta['name']} - {meta['category']}")

        # 3. Overall Bytecode Security Assessment
        has_critical = any(o["severity"] == "CRITICAL" for o in detected_opcodes) or \
                       any(s["severity"] == "CRITICAL" for s in detected_selectors)
        has_high = any(o["severity"] == "HIGH" for o in detected_opcodes) or \
                   any(s["severity"] == "HIGH" for s in detected_selectors)

        if has_critical:
            security_rating = "CRITICAL_RISK_OPCODES"
            summary = "Critical bytecode vulnerabilities detected! Contract contains high-risk opcodes/backdoors."
        elif has_high:
            security_rating = "HIGH_RISK_WARNING"
            summary = "Elevated bytecode risk: dynamic delegatecall or fee manipulation capabilities present."
        else:
            security_rating = "CLEAN_BYTECODE_STRUCTURE"
            summary = "Standard ERC-20 compliant bytecode. No malicious selfdestruct or blacklist backdoors detected."

        return {
            "bytecode_present": True,
            "bytecode_length_bytes": byte_length,
            "security_rating": security_rating,
            "detected_threats": detected_threats,
            "dangerous_opcodes": detected_opcodes,
            "function_selectors": detected_selectors,
            "has_selfdestruct": any(o["opcode"] == "SELFDESTRUCT" for o in detected_opcodes),
            "has_delegatecall": any(o["opcode"] == "DELEGATECALL" for o in detected_opcodes),
            "summary": summary
        }

bytecode_inspector = EVMBytecodeSecurityInspector()
