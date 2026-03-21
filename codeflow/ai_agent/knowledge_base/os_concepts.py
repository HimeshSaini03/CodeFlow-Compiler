"""
Operating Systems Knowledge Base
8+ OS concepts
"""

from typing import Dict, List, Optional


class OSKnowledge:
    """Knowledge base for Operating Systems concepts"""
    
    CONCEPTS = {
        'os': {
            'name': 'Operating System',
            'category': 'OS',
            'definition': 'An OS manages computer hardware and software resources. Provides common services for programs.',
            'functions': [
                'Process Management',
                'Memory Management',
                'File System',
                'Device Management',
                'Security'
            ],
            'examples': ['Windows', 'Linux', 'macOS', 'Android'],
            'related': ['Process', 'Memory', 'File System'],
            'purpose': 'Abstract hardware, provide user interface'
        },
        
        'process': {
            'name': 'Process',
            'category': 'OS',
            'definition': 'A process is a program in execution. Has its own memory space and resources.',
            'states': ['New', 'Ready', 'Running', 'Waiting', 'Terminated'],
            'components': ['Code', 'Data', 'Stack', 'Heap', 'PCB'],
            'example': 'Running CodeFlow = one process',
            'related': ['Thread', 'CPU Scheduling', 'Memory'],
            'pcb': 'Process Control Block (process metadata)'
        },
        
        'thread': {
            'name': 'Thread',
            'category': 'OS',
            'definition': 'A thread is a lightweight process. Multiple threads can exist within one process, sharing memory.',
            'vs_process': '''
Process: Separate memory, heavy
Thread: Shared memory, lightweight
''',
            'example': 'Web browser: one process, multiple threads (tabs)',
            'related': ['Process', 'Concurrency', 'Synchronization'],
            'benefits': ['Faster creation', 'Easier communication', 'Efficient']
        },
        
        'memory_management': {
            'name': 'Memory Management',
            'category': 'OS',
            'definition': 'OS manages allocation and deallocation of memory to processes. Ensures isolation and efficiency.',
            'techniques': [
                'Paging (fixed-size blocks)',
                'Segmentation (variable-size blocks)',
                'Virtual Memory (disk as RAM extension)',
                'Demand Paging (load pages as needed)'
            ],
            'example': 'Process A: 0-100MB, Process B: 100-200MB',
            'related': ['Virtual Memory', 'Paging', 'Process'],
            'goals': ['Efficiency', 'Isolation', 'Protection']
        },
        
        'virtual_memory': {
            'name': 'Virtual Memory',
            'category': 'OS',
            'definition': 'Virtual memory uses disk space as extension of RAM. Allows running programs larger than physical memory.',
            'mechanism': 'Pages swapped between RAM and disk',
            'example': '4GB RAM + 8GB swap = 12GB virtual memory',
            'related': ['Paging', 'Memory Management', 'Disk'],
            'benefits': ['Run large programs', 'Memory isolation', 'Multitasking'],
            'drawback': 'Slower than physical RAM (disk access)'
        },
        
        'scheduling': {
            'name': 'CPU Scheduling',
            'category': 'OS',
            'definition': 'Scheduling decides which process runs on CPU and when. Maximizes CPU utilization and fairness.',
            'algorithms': [
                'FCFS (First Come First Serve)',
                'SJF (Shortest Job First)',
                'Round Robin (time slices)',
                'Priority Scheduling'
            ],
            'example': 'Round Robin: each process gets 10ms time slice',
            'related': ['Process', 'CPU', 'Multitasking'],
            'metrics': ['Throughput', 'Turnaround time', 'Waiting time']
        },
        
        'file_system': {
            'name': 'File System',
            'category': 'OS',
            'definition': 'File system organizes and stores files on disk. Provides hierarchical structure.',
            'operations': ['Create', 'Read', 'Write', 'Delete', 'Move'],
            'structures': ['Files', 'Directories/Folders', 'Paths'],
            'example': 'C:/codeflow/examples/test.cf',
            'related': ['Disk', 'Storage', 'Directory'],
            'types': ['FAT32', 'NTFS', 'ext4', 'APFS']
        },
        
        'system_call': {
            'name': 'System Call',
            'category': 'OS',
            'definition': 'System call is how programs request OS services. Interface between user programs and kernel.',
            'types': [
                'Process Control (create, exit)',
                'File Management (open, read, write)',
                'Device Management (read, write)',
                'Memory Management (allocate, free)'
            ],
            'example': 'print() → write() system call → output to screen',
            'related': ['Kernel', 'API', 'OS'],
            'overhead': 'Context switch (user mode → kernel mode)'
        }
    }
    
    def __init__(self):
        self.concepts = self.CONCEPTS
    
    def get_concept(self, name: str) -> Optional[Dict]:
        """Get concept by name"""
        name_lower = name.lower()
        for key, concept in self.concepts.items():
            if name_lower in key or name_lower in concept.get('name', '').lower():
                return concept
        return None
    
    def get_all_concepts(self) -> List[str]:
        """Get list of all concept names"""
        return list(self.concepts.keys())
    
    def get_concept_count(self) -> int:
        """Get total number of concepts"""
        return len(self.concepts)