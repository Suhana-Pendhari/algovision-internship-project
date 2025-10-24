"""
Performance tracking and benchmarking utilities for AlgoVision Algorithm Visualizer.
Provides timing, statistics, and performance analysis capabilities.
"""

import time
import json
import csv
from typing import Dict, List, Any, Optional, Tuple, Callable
from dataclasses import dataclass, asdict
from collections import defaultdict, deque
import statistics
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import *

@dataclass
class PerformanceMetrics:
    """Data class for storing performance metrics."""
    algorithm: str
    data_size: int
    comparisons: int
    swaps: int
    execution_time: float
    memory_usage: float
    steps: int
    timestamp: float
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization."""
        return asdict(self)
        
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'PerformanceMetrics':
        """Create from dictionary."""
        return cls(**data)

class PerformanceTracker:
    """Tracks and analyzes algorithm performance."""
    
    def __init__(self, max_history: int = 1000):
        """
        Initialize performance tracker.
        
        Args:
            max_history: Maximum number of performance records to keep
        """
        self.max_history = max_history
        self.metrics_history = deque(maxlen=max_history)
        self.current_session = []
        self.benchmark_results = {}
        
        # Real-time tracking
        self.start_time = 0
        self.current_metrics = None
        self.is_tracking = False
        
        # Statistics
        self.algorithm_stats = defaultdict(list)
        self.data_size_stats = defaultdict(list)
        
    def start_tracking(self, algorithm: str, data_size: int):
        """
        Start tracking performance for an algorithm.
        
        Args:
            algorithm: Name of the algorithm
            data_size: Size of the data being processed
        """
        self.start_time = time.time()
        self.is_tracking = True
        self.current_metrics = PerformanceMetrics(
            algorithm=algorithm,
            data_size=data_size,
            comparisons=0,
            swaps=0,
            execution_time=0,
            memory_usage=0,
            steps=0,
            timestamp=self.start_time
        )
        
    def update_metrics(self, comparisons: int = None, swaps: int = None, 
                      steps: int = None, memory_usage: float = None):
        """
        Update current performance metrics.
        
        Args:
            comparisons: Number of comparisons made
            swaps: Number of swaps made
            steps: Number of steps executed
            memory_usage: Current memory usage in MB
        """
        if not self.is_tracking or not self.current_metrics:
            return
            
        if comparisons is not None:
            self.current_metrics.comparisons = comparisons
        if swaps is not None:
            self.current_metrics.swaps = swaps
        if steps is not None:
            self.current_metrics.steps = steps
        if memory_usage is not None:
            self.current_metrics.memory_usage = memory_usage
            
    def stop_tracking(self) -> Optional[PerformanceMetrics]:
        """
        Stop tracking and return final metrics.
        
        Returns:
            Final performance metrics, or None if not tracking
        """
        if not self.is_tracking or not self.current_metrics:
            return None
            
        self.current_metrics.execution_time = time.time() - self.start_time
        self.is_tracking = False
        
        # Add to history
        self.metrics_history.append(self.current_metrics)
        self.current_session.append(self.current_metrics)
        
        # Update statistics
        self._update_statistics(self.current_metrics)
        
        final_metrics = self.current_metrics
        self.current_metrics = None
        return final_metrics
        
    def _update_statistics(self, metrics: PerformanceMetrics):
        """Update internal statistics."""
        self.algorithm_stats[metrics.algorithm].append(metrics)
        self.data_size_stats[metrics.data_size].append(metrics)
        
    def get_algorithm_average(self, algorithm: str) -> Dict[str, float]:
        """
        Get average performance metrics for an algorithm.
        
        Args:
            algorithm: Algorithm name
            
        Returns:
            Dictionary of average metrics
        """
        if algorithm not in self.algorithm_stats:
            return {}
            
        metrics_list = self.algorithm_stats[algorithm]
        if not metrics_list:
            return {}
            
        return {
            'avg_time': statistics.mean(m.time for m in metrics_list),
            'avg_comparisons': statistics.mean(m.comparisons for m in metrics_list),
            'avg_swaps': statistics.mean(m.swaps for m in metrics_list),
            'avg_steps': statistics.mean(m.steps for m in metrics_list),
            'avg_memory': statistics.mean(m.memory_usage for m in metrics_list),
            'count': len(metrics_list)
        }
        
    def get_data_size_average(self, data_size: int) -> Dict[str, float]:
        """
        Get average performance metrics for a specific data size.
        
        Args:
            data_size: Data size
            
        Returns:
            Dictionary of average metrics
        """
        if data_size not in self.data_size_stats:
            return {}
            
        metrics_list = self.data_size_stats[data_size]
        if not metrics_list:
            return {}
            
        return {
            'avg_time': statistics.mean(m.execution_time for m in metrics_list),
            'avg_comparisons': statistics.mean(m.comparisons for m in metrics_list),
            'avg_swaps': statistics.mean(m.swaps for m in metrics_list),
            'avg_steps': statistics.mean(m.steps for m in metrics_list),
            'avg_memory': statistics.mean(m.memory_usage for m in metrics_list),
            'count': len(metrics_list)
        }
        
    def get_performance_comparison(self, algorithms: List[str]) -> Dict[str, Dict[str, float]]:
        """
        Compare performance between multiple algorithms.
        
        Args:
            algorithms: List of algorithm names to compare
            
        Returns:
            Dictionary with comparison data
        """
        comparison = {}
        
        for algorithm in algorithms:
            comparison[algorithm] = self.get_algorithm_average(algorithm)
            
        return comparison
        
    def get_recent_metrics(self, count: int = 10) -> List[PerformanceMetrics]:
        """
        Get recent performance metrics.
        
        Args:
            count: Number of recent metrics to return
            
        Returns:
            List of recent performance metrics
        """
        return list(self.metrics_history)[-count:]
        
    def clear_history(self):
        """Clear all performance history."""
        self.metrics_history.clear()
        self.current_session.clear()
        self.algorithm_stats.clear()
        self.data_size_stats.clear()
        
    def export_to_json(self, filename: str):
        """
        Export performance data to JSON file.
        
        Args:
            filename: Output filename
        """
        data = {
            'session_metrics': [m.to_dict() for m in self.current_session],
            'history_metrics': [m.to_dict() for m in self.metrics_history],
            'algorithm_stats': {
                alg: [m.to_dict() for m in metrics] 
                for alg, metrics in self.algorithm_stats.items()
            },
            'data_size_stats': {
                str(size): [m.to_dict() for m in metrics] 
                for size, metrics in self.data_size_stats.items()
            }
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
            
    def export_to_csv(self, filename: str):
        """
        Export performance data to CSV file.
        
        Args:
            filename: Output filename
        """
        if not self.metrics_history:
            return
            
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            
            # Write header
            writer.writerow([
                'algorithm', 'data_size', 'comparisons', 'swaps', 
                'execution_time', 'memory_usage', 'steps', 'timestamp'
            ])
            
            # Write data
            for metrics in self.metrics_history:
                writer.writerow([
                    metrics.algorithm, metrics.data_size, metrics.comparisons,
                    metrics.swaps, metrics.execution_time, metrics.memory_usage,
                    metrics.steps, metrics.timestamp
                ])
                
    def get_memory_usage(self) -> float:
        """
        Get current memory usage in MB.
        
        Returns:
            Memory usage in MB
        """
        try:
            import psutil
            process = psutil.Process()
            return process.memory_info().rss / 1024 / 1024  # Convert to MB
        except ImportError:
            # Fallback if psutil is not available
            return 0.0
            
    def benchmark_algorithm(self, algorithm_func: Callable, data: List[int], 
                           iterations: int = 5) -> Dict[str, float]:
        """
        Benchmark an algorithm with multiple iterations.
        
        Args:
            algorithm_func: Algorithm function to benchmark
            data: Data to process
            iterations: Number of iterations to run
            
        Returns:
            Dictionary with benchmark results
        """
        times = []
        comparisons_list = []
        swaps_list = []
        
        for _ in range(iterations):
            # Create a copy of data for each iteration
            test_data = data.copy()
            
            # Time the algorithm
            start_time = time.time()
            
            # Run algorithm and collect metrics
            comparisons = 0
            swaps = 0
            
            for step_data in algorithm_func(test_data):
                if 'comparisons' in step_data:
                    comparisons = step_data['comparisons']
                if 'swaps' in step_data:
                    swaps = step_data['swaps']
                    
            end_time = time.time()
            
            times.append(end_time - start_time)
            comparisons_list.append(comparisons)
            swaps_list.append(swaps)
            
        return {
            'avg_time': statistics.mean(times),
            'min_time': min(times),
            'max_time': max(times),
            'std_time': statistics.stdev(times) if len(times) > 1 else 0,
            'avg_comparisons': statistics.mean(comparisons_list),
            'avg_swaps': statistics.mean(swaps_list),
            'iterations': iterations
        }
        
    def get_performance_summary(self) -> Dict[str, Any]:
        """
        Get a summary of all performance data.
        
        Returns:
            Dictionary with performance summary
        """
        if not self.metrics_history:
            return {}
            
        total_runs = len(self.metrics_history)
        algorithms = list(self.algorithm_stats.keys())
        data_sizes = list(self.data_size_stats.keys())
        
        # Calculate overall statistics
        all_times = [m.execution_time for m in self.metrics_history]
        all_comparisons = [m.comparisons for m in self.metrics_history]
        all_swaps = [m.swaps for m in self.metrics_history]
        
        return {
            'total_runs': total_runs,
            'algorithms_tested': algorithms,
            'data_sizes_tested': sorted(data_sizes),
            'overall_stats': {
                'avg_time': statistics.mean(all_times),
                'avg_comparisons': statistics.mean(all_comparisons),
                'avg_swaps': statistics.mean(all_swaps),
                'fastest_time': min(all_times),
                'slowest_time': max(all_times)
            },
            'algorithm_summaries': {
                alg: self.get_algorithm_average(alg) 
                for alg in algorithms
            }
        }
        
    def get_efficiency_score(self, metrics: PerformanceMetrics) -> float:
        """
        Calculate an efficiency score for performance metrics.
        
        Args:
            metrics: Performance metrics
            
        Returns:
            Efficiency score (0-100, higher is better)
        """
        # Normalize metrics (lower is better for time, comparisons, swaps)
        time_score = max(0, 100 - (metrics.execution_time * 1000))  # Convert to ms
        comparison_score = max(0, 100 - (metrics.comparisons / metrics.data_size * 10))
        swap_score = max(0, 100 - (metrics.swaps / metrics.data_size * 10))
        
        # Weighted average
        efficiency = (time_score * 0.4 + comparison_score * 0.3 + swap_score * 0.3)
        return min(100, max(0, efficiency))
        
    def get_algorithm_ranking(self) -> List[Tuple[str, float]]:
        """
        Get algorithms ranked by average efficiency.
        
        Returns:
            List of (algorithm, efficiency_score) tuples, sorted by efficiency
        """
        rankings = []
        
        for algorithm in self.algorithm_stats.keys():
            avg_metrics = self.get_algorithm_average(algorithm)
            if avg_metrics:
                # Create a mock metrics object for efficiency calculation
                mock_metrics = PerformanceMetrics(
                    algorithm=algorithm,
                    data_size=50,  # Default size
                    comparisons=int(avg_metrics['avg_comparisons']),
                    swaps=int(avg_metrics['avg_swaps']),
                    execution_time=avg_metrics['avg_time'],
                    memory_usage=avg_metrics['avg_memory'],
                    steps=int(avg_metrics['avg_steps']),
                    timestamp=time.time()
                )
                
                efficiency = self.get_efficiency_score(mock_metrics)
                rankings.append((algorithm, efficiency))
                
        return sorted(rankings, key=lambda x: x[1], reverse=True)
