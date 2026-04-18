"""
Test Runner for pyava Compiler
Runs all example files through the compiler and displays results
"""

import os
import sys
from pathlib import Path
from compiler import PyavaCompiler


def run_examples():
    """Run all example files"""
    examples_dir = Path(__file__).parent / 'examples'
    
    if not examples_dir.exists():
        print("Examples directory not found!")
        return
    
    # Get all .pjava files
    example_files = sorted(examples_dir.glob('*.pjava'))
    
    if not example_files:
        print("No example files found!")
        return
    
    print("=" * 70)
    print("pyava Compiler - Test Suite")
    print("=" * 70)
    
    for example_file in example_files:
        print(f"\n{'=' * 70}")
        print(f"File: {example_file.name}")
        print("=" * 70)
        
        # Read source code
        with open(example_file, 'r') as f:
            source_code = f.read()
        
        # Display source code
        print("\n--- Source Code ---\n")
        lines = source_code.split('\n')
        for i, line in enumerate(lines, 1):
            print(f"{i:2d}: {line}")
        
        # Compile
        print("\n--- Compilation ---\n")
        compiler = PyavaCompiler(verbose=False)
        result = compiler.compile(source_code)
        
        if result.success:
            print("[OK] Compilation successful!")
            print(f"  Generated {len(result.intermediate_code)} intermediate code instructions")
        else:
            print("[FAIL] Compilation failed!")
            for error in result.errors:
                print(f"  ERROR: {error}")
            continue
        
        # Display intermediate code
        print("\n--- Intermediate Code (3-Address Code) ---\n")
        for i, instr in enumerate(result.intermediate_code, 1):
            print(f"{i:3d}: {str(instr)}")


def test_interactive():
    """Test with interactive input"""
    print("\n" + "=" * 70)
    print("pyava Compiler - Interactive Mode")
    print("=" * 70)
    print("\nEnter pyava code (Ctrl+D to compile, Ctrl+Z then Enter on Windows):\n")
    
    lines = []
    try:
        while True:
            line = input()
            lines.append(line)
    except EOFError:
        pass
    
    source_code = '\n'.join(lines)
    
    if not source_code.strip():
        print("No input provided")
        return
    
    print("\n--- Compiling ---\n")
    compiler = PyavaCompiler(verbose=True)
    result = compiler.compile(source_code)
    
    compiler.print_result()


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '-i':
        test_interactive()
    else:
        run_examples()

