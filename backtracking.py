"""
The nqueens problem is of placing N queens on a N * N
chess board such that no queen can attack any other queens placed
on that chess board.
This means that one queen cannot have any other queen on its horizontal, vertical and
diagonal lines.

Experimento de Escalabilidad: n = 4, 8, 12, 16, 20 reinas
"""

from __future__ import annotations
import time
import tracemalloc
import sys

def is_safe(board: list[list[int]], row: int, column: int) -> bool:
    """
    This function returns a boolean value True if it is safe to place a queen there
    considering the current state of the board.
    """
    n = len(board)  # Size of the board

    # Check if there is any queen in the same upper column,
    # left upper diagonal and right upper diagonal
    return (
        all(board[i][j] != 1 for i, j in zip(range(row), [column] * row))
        and all(
            board[i][j] != 1
            for i, j in zip(range(row - 1, -1, -1), range(column - 1, -1, -1))
        )
        and all(
            board[i][j] != 1
            for i, j in zip(range(row - 1, -1, -1), range(column + 1, n))
        )
    )


def solve(board: list[list[int]], row: int, solutions: list) -> bool:
    """
    This function creates a state space tree and calls the safe function until it
    receives a False Boolean and terminates that branch and backtracks to the next
    possible solution branch.
    """
    if row >= len(board):
        """
        If the row number exceeds N, we have a board with a successful combination
        and that combination is appended to the solution list.
        """
        # Hacemos una copia profunda del tablero
        solutions.append([row[:] for row in board])
        return True
    
    solution_found = False
    for i in range(len(board)):
        """
        For every row, it iterates through each column to check if it is feasible to
        place a queen there.
        If all the combinations for that particular branch are successful, the board is
        reinitialized for the next possible combination.
        """
        if is_safe(board, row, i):
            board[row][i] = 1
            # Continuamos buscando más soluciones (no retornamos inmediatamente)
            solve(board, row + 1, solutions)
            board[row][i] = 0
    
    return solution_found


def printboard(board: list[list[int]]) -> None:
    """
    Prints the boards that have a successful combination.
    """
    for i in range(len(board)):
        for j in range(len(board)):
            if board[i][j] == 1:
                print("Q", end=" ")  # Queen is present
            else:
                print(".", end=" ")  # Empty cell
        print()


def run_nqueens_experiment(n_values: list[int]):
    """
    Ejecuta el experimento de escalabilidad para diferentes valores de n
    """
    print("=" * 60)
    print("EXPERIMENTO DE ESCALABILIDAD - PROBLEMA DE LAS N REINAS")
    print("=" * 60)
    
    results = []
    
    for n in n_values:
        print(f"\n--- Ejecutando para n = {n} ---")
        
        # Inicializar variables para medición
        solutions = []
        board = [[0 for _ in range(n)] for _ in range(n)]
        
        # Iniciar medición de memoria
        tracemalloc.start()
        
        # Iniciar medición de tiempo
        start_time = time.time()
        
        try:
            # Ejecutar algoritmo
            solve(board, 0, solutions)
            
            # Finalizar mediciones
            end_time = time.time()
            current, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()
            
            # Calcular métricas
            execution_time = end_time - start_time
            memory_used_mb = peak / 10**6  # Convertir a MB
            
            # Registrar resultados
            result = {
                'n': n,
                'execution_time': execution_time,
                'memory_used_mb': memory_used_mb,
                'solutions_found': len(solutions),
                'status': 'ÉXITO'
            }
            
            print(f"Tiempo de ejecución: {execution_time:.4f} segundos")
            print(f"Memoria utilizada: {memory_used_mb:.2f} MB")
            print(f"Soluciones encontradas: {len(solutions)}")
            
        except Exception as e:
            # En caso de error
            end_time = time.time()
            tracemalloc.stop()
            
            result = {
                'n': n,
                'execution_time': end_time - start_time,
                'memory_used_mb': 0,
                'solutions_found': 0,
                'status': f'FALLÓ - {str(e)}'
            }
            
            print(f"ERROR: {str(e)}")
            print(f"Tiempo hasta el fallo: {end_time - start_time:.4f} segundos")
        
        results.append(result)
    
    return results


def print_summary(results):
    """
    Imprime un resumen de los resultados del experimento
    """
    print("\n" + "=" * 80)
    print("RESUMEN DEL EXPERIMENTO")
    print("=" * 80)
    print(f"{'n':<4} {'Tiempo (s)':<12} {'Memoria (MB)':<12} {'Soluciones':<12} {'Estado':<15}")
    print("-" * 80)
    
    for result in results:
        print(f"{result['n']:<4} {result['execution_time']:<12.4f} "
              f"{result['memory_used_mb']:<12.2f} {result['solutions_found']:<12} {result['status']:<15}")


def main():
    """
    Función principal que ejecuta el experimento completo
    """
    # Valores de n a probar
    n_values = [4, 8, 12, 16, 20]
    
    # Ejecutar experimento
    results = run_nqueens_experiment(n_values)
    
    # Mostrar resumen
    print_summary(results)
    
    # Análisis adicional
    print("\n" + "=" * 80)
    print("ANÁLISIS DE RESULTADOS")
    print("=" * 80)
    
    # Verificar si algún algoritmo falló
    failures = [r for r in results if 'FALLÓ' in r['status']]
    if failures:
        print(f"Algoritmo falló en los siguientes tamaños: {[f['n'] for f in failures]}")
    else:
        print("El algoritmo completó todos los tamaños sin fallos.")
    
    # Mostrar crecimiento del tiempo de ejecución
    print("\nCrecimiento del tiempo de ejecución:")
    for i in range(1, len(results)):
        if results[i]['status'] == 'ÉXITO' and results[i-1]['status'] == 'ÉXITO':
            growth = results[i]['execution_time'] / results[i-1]['execution_time']
            print(f"n={results[i-1]['n']} -> n={results[i]['n']}: {growth:.2f}x")


if __name__ == "__main__":
    main()
