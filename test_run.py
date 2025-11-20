import sys
import traceback

# Add the current directory to path
sys.path.insert(0, '.')

try:
    from termgraph.termgraph import main
    sys.argv = ['termgraph.py', 'test_highlight.dat', '--highlight-range', '30-60,80-100', '--highlight-colors', 'red', 'green', '--highlight-ticks', '■', '●']
    print(f"Running with args: {sys.argv}")
    main()
except Exception as e:
    print(f"Error: {e}")
    traceback.print_exc()
