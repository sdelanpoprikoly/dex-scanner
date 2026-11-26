"""Реестр сетей и DEX. Начальный список, адаптеры подключаются на Этапах 2-3."""

NETWORKS: dict[str, list[str]] = {
    "BNB Chain": ["PancakeSwap", "Uniswap", "SushiSwap"],
    "Base": ["Uniswap", "Aerodrome", "SushiSwap"],
    "Solana": ["Raydium", "Orca", "Meteora"],
    "Arbitrum": ["Uniswap", "SushiSwap", "Camelot"],
    "Polygon": ["Uniswap", "QuickSwap", "SushiSwap"],
    "Optimism": ["Uniswap", "Velodrome", "SushiSwap"],
    "Avalanche": ["Trader Joe", "Uniswap", "SushiSwap"],
}
