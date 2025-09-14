def main():
    todo_list = []

    print("=== To-Do List Program ===")
    print("คำสั่งที่ใช้ได้: add <งาน>, list, remove <หมายเลข>, exit")

    while True:
        command = input("> ").strip()

        # คำสั่ง add
        if command.startswith("add "):
            task = command[4:].strip()
            if task:
                todo_list.append(task)
                print(f"เพิ่มงาน: {task}")
            else:
                print("กรุณาระบุชื่องานด้วยครับ")

        # คำสั่ง list
        elif command == "list":
            if not todo_list:
                print("ไม่มีงานในลิสต์")
            else:
                print("รายการงานที่ต้องทำ:")
                for i, task in enumerate(todo_list, start=1):
                    print(f"{i}. {task}")

        # คำสั่ง remove
        elif command.startswith("remove "):
            try:
                index = int(command.split()[1]) - 1
                if 0 <= index < len(todo_list):
                    removed_task = todo_list.pop(index)
                    print(f"ลบงาน: {removed_task}")
                else:
                    print("หมายเลขงานไม่ถูกต้อง")
            except (IndexError, ValueError):
                print("กรุณาระบุหมายเลขงานให้ถูกต้อง เช่น remove 2")

        # คำสั่ง exit
        elif command == "exit":
            print("ออกจากโปรแกรมแล้วครับ 👋")
            break

        else:
            print("ไม่รู้จักคำสั่งนี้ ลองใหม่อีกครั้ง")


if __name__ == "__main__":
    main()
