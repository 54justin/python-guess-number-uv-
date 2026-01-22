import random
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()

def generate_number():
    return ''.join(random.sample('0123456789', 4))

def calculate_ab(secret, guess):
    a = sum(1 for s, g in zip(secret, guess) if s == g)
    b = sum(1 for g in guess if g in secret) - a
    return a, b

def main():
    console.print(Panel('[bold green]Welcome to the Guess Number Game (xAxB)![/bold green]', title='Game Start'))
    
    secret = generate_number()
    attempts = 0
    
    # console.print(f'(Debug: Secret is {secret})', style='dim')

    while True:
        guess = Prompt.ask('[bold cyan]Please enter 4 distinct digits[/bold cyan]')
        
        if len(guess) != 4 or not guess.isdigit() or len(set(guess)) != 4:
            console.print('[bold red]Invalid input![/bold red] Please enter exactly 4 unique digits.')
            continue
            
        attempts += 1
        a, b = calculate_ab(secret, guess)
        
        console.print(f'Result: [yellow]{a}A{b}B[/yellow]')
        
        if a == 4:
            console.print(Panel(f'[bold green]Components! You guessed the number {secret} correctly in {attempts} attempts![/bold green]', title='Victory'))
            break

if __name__ == '__main__':
    main()
