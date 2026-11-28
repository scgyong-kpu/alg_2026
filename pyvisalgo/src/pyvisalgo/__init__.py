from .core.config import get_config_path
from .core.data import Data
from .core.dummy import DummyVisualizer
from .core.runner import load_datasets, next_data, reset, run_visualizer, running, set_action
from .visualizers.array import (
    BinarySearchVisualizer,
    BinaryTreeArrayVisualizer,
    BubbleSortVisualizer,
    CountSortVisualizer,
    FindMaxVisualizer,
    HeapSortVisualizer,
    InsertionSortVisualizer,
    MergeBattleVisualizer,
    MergeSortVisualizer,
    MergeSortHeroWarsVisualizer,
    QuickSortVisualizer,
    RadixLsdVisualizer,
    RadixMsdWordsVisualizer,
    SequentialSearchVisualizer,
    SelectionVisualizer,
    SelectionSortVisualizer,
    ShellSortVisualizer,
    VerticalBubbleSortVisualizer,
)
from .visualizers.euler import EulerCircuitVisualizer
from .visualizers.floyd_warshall import FloydWarshallVisualizer
from .visualizers.closest_pair import ClosestPairVisualizer
from .visualizers.graph_representation import GraphRepresentationVisualizer
from .visualizers.kruskal import KruskalVisualizer
from .visualizers.prim import PrimVisualizer
from .visualizers.mst_tsp import MstTspVisualizer
from .visualizers.dijkstra import DijkstraVisualizer
from .visualizers.astar import AStarVisualizer
from .visualizers.knapsack import FractionalKnapsackVisualizer
from .visualizers.knapsack_dp import KnapsackDpVisualizer
from .visualizers.coin_change import CoinChangeVisualizer
from .visualizers.huffman import HuffmanVisualizer
from .visualizers.job_sched import JobScheduleVisualizer
from .visualizers.bin_packing import BinPackingVisualizer
from .visualizers.clustering import ClusteringVisualizer
from .visualizers.set_cover import CitySetCoverVisualizer, CoverComparisonVisualizer, SetCoverVisualizer
from .visualizers.heap_queue import HeapQueueVisualizer
from .visualizers.knight import KnightsTourVisualizer
from .visualizers.matrix import MatrixMultiplicationVisualizer
from .visualizers.chained_matrix import ChainedMatrixVisualizer


def visualizer(name, enabled=True):
    reset()
    if not enabled:
        return DummyVisualizer()
    if name == "bin_packing":
        return BinPackingVisualizer("Bin Packing")
    if name == "clustering":
        return ClusteringVisualizer("Clustering")
    if name == "find_max":
        return FindMaxVisualizer("Find Max")
    if name == "search_seq":
        return SequentialSearchVisualizer("Sequential Search")
    if name == "search_bin":
        return BinarySearchVisualizer("Binary Search")
    if name == "bubble_sort":
        return BubbleSortVisualizer("Bubble Sort")
    if name == "bubble_sort_vertical":
        return VerticalBubbleSortVisualizer("Bubble Sort")
    if name == "selection_sort":
        return SelectionSortVisualizer("Selection Sort")
    if name == "insertion_sort":
        return InsertionSortVisualizer("Insertion Sort")
    if name == "shell_sort":
        return ShellSortVisualizer("Shell Sort")
    if name == "merge_sort":
        return MergeSortVisualizer("Merge Sort")
    if name == "merge_battle":
        return MergeBattleVisualizer("Merge Battle")
    if name == "merge_sort_hero_wars":
        return MergeSortHeroWarsVisualizer("Merge Sort: Hero Wars")
    if name == "quick_sort":
        return QuickSortVisualizer("Quick Sort")
    if name == "quick_sort_partition":
        return QuickSortVisualizer("Quick Sort: Partition").set_fine_sections(True)
    if name == "selection":
        return SelectionVisualizer("Selection")
    if name == "closest_pair":
        return ClosestPairVisualizer("Closest Pair")
    if name == "graph_representation":
        return GraphRepresentationVisualizer("Graph Representation")
    if name == "kruskal":
        return KruskalVisualizer("Kruskal")
    if name == "prim":
        return PrimVisualizer("Prim")
    if name == "mst_tsp":
        return MstTspVisualizer("TSP using MST")
    if name == "dijkstra":
        return DijkstraVisualizer("Dijkstra")
    if name == "astar":
        return AStarVisualizer("A*")
    if name == "knapsack_greedy":
        return FractionalKnapsackVisualizer("Fractional Knapsack")
    if name == "knapsack_dp":
        return KnapsackDpVisualizer("0-1 Knapsack")
    if name == "coin_change":
        return CoinChangeVisualizer("Coin Change")
    if name == "huffman":
        return HuffmanVisualizer("Huffman Coding")
    if name == "job_sched":
        return JobScheduleVisualizer("Job Scheduling")
    if name == "set_cover":
        return SetCoverVisualizer("Set Cover")
    if name == "cover_comparison":
        return CoverComparisonVisualizer("Set Cover")
    if name == "set_cover_2d":
        return CitySetCoverVisualizer("Set Cover: 학교 세우기")
    if name == "heap_queue":
        return HeapQueueVisualizer("heapq")
    if name == "binary_tree_array":
        return BinaryTreeArrayVisualizer("Binary Tree in Array")
    if name == "heap_sort":
        return HeapSortVisualizer("Heap Sort")
    if name == "count_sort":
        return CountSortVisualizer("Count Sort")
    if name == "radix_lsd":
        return RadixLsdVisualizer("Radix Sort: LSD")
    if name == "radix_msd_words":
        return RadixMsdWordsVisualizer("Radix Sort: MSD")
    if name == "euler":
        return EulerCircuitVisualizer("Euler Circuit")
    if name == "floyd_warshall":
        return FloydWarshallVisualizer("Floyd-Warshall")
    if name == "matrix_mult":
        return MatrixMultiplicationVisualizer("Matrix Multiplication")
    if name == "chained_matrix_mult":
        return ChainedMatrixVisualizer("Chained Matrix Multiplication")
    if name == "knights_tour":
        return KnightsTourVisualizer("Knight's Tour")
    return DummyVisualizer()


def test_func():
    return "pyvisalgo is installed"


__all__ = [
    "DummyVisualizer",
    "Data",
    "BubbleSortVisualizer",
    "BinarySearchVisualizer",
    "BinaryTreeArrayVisualizer",
    "CountSortVisualizer",
    "ClosestPairVisualizer",
    "EulerCircuitVisualizer",
    "FloydWarshallVisualizer",
    "FindMaxVisualizer",
    "GraphRepresentationVisualizer",
    "HeapSortVisualizer",
    "HeapQueueVisualizer",
    "InsertionSortVisualizer",
    "KnightsTourVisualizer",
    "KruskalVisualizer",
    "MatrixMultiplicationVisualizer",
    "ChainedMatrixVisualizer",
    "PrimVisualizer",
    "MstTspVisualizer",
    "DijkstraVisualizer",
    "AStarVisualizer",
    "FractionalKnapsackVisualizer",
    "KnapsackDpVisualizer",
    "CoinChangeVisualizer",
    "MergeSortVisualizer",
    "MergeBattleVisualizer",
    "MergeSortHeroWarsVisualizer",
    "QuickSortVisualizer",
    "RadixLsdVisualizer",
    "RadixMsdWordsVisualizer",
    "SequentialSearchVisualizer",
    "SelectionVisualizer",
    "SelectionSortVisualizer",
    "ShellSortVisualizer",
    "VerticalBubbleSortVisualizer",
    "get_config_path",
    "load_datasets",
    "next_data",
    "reset",
    "run_visualizer",
    "running",
    "set_action",
    "test_func",
    "visualizer",
]
