# Soal 1 - Game Character (class, object, __init__, self, method, inheritance)
# Baca instruksi lengkap di README.md pada folder ini.


class Character:
    """Karakter dasar dalam sebuah game."""

    def __init__(self, name, max_hp):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp

    def take_damage(self, amount):
        """Kurangi hp. hp tidak boleh di bawah 0. amount <= 0 diabaikan."""
        if amount <= 0:
            return 
        self.hp = self.hp - amount
        if self.hp < 0:
            self.hp = 0
        


    def heal(self, amount):
        """
        Tambah hp. hp tidak boleh melebihi max_hp. amount <= 0 diabaikan.
        Karakter yang sudah mati (hp == 0) tidak bisa disembuhkan.
        """
        if amount <= 0:
            return 
        if self.hp == 0:
            return 
        self.hp = self.hp + amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp


    def is_alive(self):
        """Kembalikan True jika hp lebih dari 0, selain itu False."""
        if self.hp > 0:
            return True
        else:
            return False

    def get_info(self):
        """Kembalikan string dengan format 'Arthur | HP: 80/100'."""
        return f"{self.name} | HP: {self.hp}/{self.max_hp}"

# TODO: buat class Mage yang MEWARISI Character.
#
# Mage punya atribut tambahan max_mana dan mana (nilai awal mana penuh),
# serta method cast_spell(target, cost, damage), restore_mana(amount),
# dan get_mana_info().
# Baca detailnya di README.md.

class Mage(Character):
    def __init__(self, name, max_hp, max_mana):
        super().__init__(name, max_hp)
        self.max_mana = max_mana
        self.mana = max_mana

    def cast_spell(self, target, cost, damage):
        if self.hp == 0 or self.mana < cost:
            return False
        self.mana = self.mana - cost
        target.take_damage(damage)
        return True




    def restore_mana(self, amount):
        if amount <= 0:
            return 
        self.mana = self.mana + amount
        if self.mana >= self.max_mana:
            self.mana = self.max_mana
        
        
        
# `Merlin \| MANA: 30/50`.
    def get_mana_info(self):
        return f"{self.name} | MANA: {self.mana}/{self.max_mana}"







if __name__ == "__main__":
    # TODO: buat minimal dua Character dan satu Mage, panggil method-nya,
    #       lalu print hasilnya untuk memastikan semuanya berjalan.
    arthur = Character("Arthur", 100)
    goblin = Character("Goblin", 40)
    merlin = Mage("Merlin", 80, 50)

    arthur.take_damage(30)
    arthur.heal(10)
    print(arthur.get_info())
    berhasil = merlin.cast_spell(goblin, 20, 15)
    print("Mantra pertama berhasil?", berhasil)
    print(goblin.get_info())
    gagal = merlin.cast_spell(goblin, 60, 15)
    print("Mantra kedua berhasil?", gagal)
    print(merlin.get_info())
    print(merlin.get_mana_info())
    merlin.restore_mana(100)
    print(merlin.get_mana_info())
    arthur.take_damage(500)
    arthur.heal(20)
    print(arthur.get_info())
    print("Arthur masih hidup?", arthur.is_alive())

