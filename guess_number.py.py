import random

def guess_number():
    secret_number = random.randint(1, 100)
    attempts = 5
    
    print("=" * 50)
    print("   ВІТАЄМО В ГРІ 'ВГАДАЙ ЧИСЛО'!")
    print("=" * 50)
    print(f"Я загадав число від 1 до 100.")
    print(f"У вас є {attempts} спроб, щоб його вгадати.\n")
    
    for attempt in range(1, attempts + 1):
        try:
            guess = int(input(f"Спроба {attempt}/{attempts}. Введіть ваше число: "))
        except ValueError:
            print("❌ Помилка! Будь ласка, введіть ціле число.")
            continue
        
        if guess < 1 or guess > 100:
            print("⚠️ Число повинно бути в діапазоні від 1 до 100!")
            continue
        
        if guess == secret_number:
            print(f"\n🎉 ВІТАЄМО! Ви вгадали правильне число {secret_number} за {attempt} спроб(-у)!")
            print("Ви перемогли! 🎊")
            return
        
        elif guess < secret_number:
            print("📉 Занадто низько!")
        else:
            print("📈 Занадто високо!")
        
        if attempt < attempts:
            print(f"Залишилось {attempts - attempt} спроб.\n")
    
    print("\n" + "=" * 50)
    print(f"😔 Вибачте, у вас закінчилися спроби.")
    print(f"Правильне число було: {secret_number}")
    print("=" * 50)


if __name__ == "__main__":
    guess_number()