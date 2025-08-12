from random import choice

def variant_game(user_choice: int):
    variant = [1, 2, 3, 4, 5]
    computer_choice = choice(variant)
    if user_choice == computer_choice:
        return f"Вы угадали! 🎉 {user_choice} = {computer_choice}"
    else:
        return f"Не угадали 😢. Компьютер выбрал {computer_choice}. Попробуйте ещё раз."
print("ok")