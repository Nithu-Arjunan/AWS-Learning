
from rag_engine import SimpleRAG

rag = SimpleRAG()

query = """
Vehicle collision claim for AED 15000.
Check accident coverage, claim limits,
deductibles, required documents and exclusions.
"""

results = rag.retrieve(query, top_k=4)

print("\nRETRIEVED POLICY SECTIONS:\n")

for index, section in enumerate(results, start=1):
    print(f"\n--- Section {index} ---")
    print(section)
