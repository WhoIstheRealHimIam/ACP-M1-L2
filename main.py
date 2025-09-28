import colorama
from colorama import Fore,Style
from textblob import TextBlob
colorama.init()

print(f"{Fore.BLUE} Welcome to polarity test chatbot! {Style.RESET_ALL}")
name = input(f"{Fore.CYAN} reEnter your name. {Style.RESET_ALL}").strip()
conv_hist =[]
if not name:
    name=="X"

print(f"{Fore.YELLOW}Hello Agent {name}!")
print("Enter a sentence and i will judge the mood of it")
print(f"Type{Fore.MAGENTA}'reset' {Fore.GREEN}, {Fore.RED} 'history'{Fore.MAGENTA}, 'exit', {Fore.CYAN} to quit {Style.RESET_ALL}")

while True:
    user_input = input(f"{Fore.RED}>>{Style.RESET_ALL}").strip()
    
    if not user_input:
        print(f"{Fore.GREEN} check for errors and enter a valid cmd.{Style.RESET_ALL}")
        continue
    
    if user_input.lower()=='exit':
     print(f"\n{Fore.MAGENTA}goodbye {name} {Style.RESET_ALL}")
     break

    elif user_input.lower()=='reset':
       conv_hist.clear()
       print(f"\n{Fore.YELLOW}history cleared {Style.RESET_ALL}")
       continue

    elif user_input.lower()=='history':
       if not conv_hist:
        print(f"\n{Fore.RED}no history {Style.RESET_ALL}")

       else:
          print(f"\n{Fore.CYAN}Conv hist: {Style.RESET_ALL}")
          for idx , (text,polarity, sentiment_type) in enumerate(conv_hist, start=1):
             if sentiment_type=="Positive":
                color=Fore.GREEN
                emoji="😁"
             elif sentiment_type=="Negative":
                color=Fore.RED
                emoji="😔"
             else:
                color=Fore.YELLOW
                emoji="😑"


             print(f"{idx}. {color}{emoji}{text}"f"Polarity= {polarity:.2f}{sentiment_type}{Style.RESET_ALL}")

       continue



    polarity=TextBlob(user_input).sentiment.polarity
    if polarity>0.25:
       sentiment_type="Positive"
       color=Fore.GREEN
       emoji="😁"

    if polarity<-0.25:
       sentiment_type="Negative"
       color=Fore.RED
       emoji="😔"
    else:
       sentiment_type="Neutral"
       color=Fore.YELLOW
       emoji='😑'




    conv_hist.append((user_input, polarity, sentiment_type))


    print(f"{color}{emoji}{sentiment_type} polarity detected "f"(Polarity: {polarity:.2f}{Style.RESET_ALL})")
