from collections import deque
import re

class Cola:
    def __init__(self):
        self.items = deque()

    def encolar(self, elemento):
        """Agrega elemento al final de la cola."""
        self.items.append(elemento)

    def desencolar(self):
        """Quita y devuelve el primer elemento; devuelve None si vacía."""
        return self.items.popleft() if self.items else None

    def esta_vacia(self):
        return len(self.items) == 0

    def __len__(self):
        return len(self.items)

    def __str__(self):
        return str(list(self.items))

class SistemaTurnos:
    def __init__(self):
        # maps servicio_id (int) -> Cola
        self.queues = {}
        # maps servicio_id -> siguiente número entero de ticket
        self.next_ticket = {}

    def _ensure_service(self, servicio):
        if servicio not in self.queues:
            self.queues[servicio] = Cola()
            self.next_ticket[servicio] = 1

    def llegada(self, servicio):
        """Registra la llegada a la cola 'servicio' y devuelve el ticket asignado (ej: '2-001')."""
        self._ensure_service(servicio)
        ticket_num = self.next_ticket[servicio]
        ticket = f"{servicio}-{ticket_num:03d}"   # formato S-NNN
        self.queues[servicio].encolar(ticket)
        self.next_ticket[servicio] += 1
        return ticket

    def atender(self, servicio):
        """Atiende (desencola) el siguiente ticket de la cola 'servicio'. Devuelve el ticket o None."""
        if servicio not in self.queues or self.queues[servicio].esta_vacia():
            return None
        return self.queues[servicio].desencolar()

    def estado(self):
        """Devuelve una cadena con el estado de todas las colas (para mostrar en consola)."""
        if not self.queues:
            return "No hay servicios registrados."
        lines = []
        for s in sorted(self.queues.keys()):
            q = self.queues[s]
            lines.append(f"Servicio {s}: {len(q)} clientes -> {q}")
        return "\n".join(lines)

def parse_command(text):
    """Acepta entradas como 'C2', 'C 2', 'A3', 'S', 'Q'."""
    text = text.strip()
    if not text:
        return None, None
    # comando S o Q
    if text.upper() in ("S", "Q"):
        return text.upper(), None
    # buscar patrón letra (C/A) y dígitos
    m = re.match(r'^([CA])\s*(\d+)$', text, re.I)
    if m:
        cmd = m.group(1).upper()
        servicio = int(m.group(2))
        return cmd, servicio
    return None, None

def main():
    sistema = SistemaTurnos()
    print("="*40)
    print("Simulador de colas - Compañía de Seguros")
    print("Llegada:  C<servicio>  (ej. C2)    -> asigna turno")
    print("Atender:  A<servicio>  (ej. A2)    -> llama siguiente cliente")
    print("Estado:   S                     -> muestra colas")
    print("Salir:    Q")
    print("="*40)

    while True:
        entrada = input("Comando: ").strip()
        cmd, servicio = parse_command(entrada)

        if cmd is None:
            print("Comando no válido. Usa C<n>, A<n>, S o Q.")
            continue

        if cmd == "Q":
            print("Saliendo...")
            break

        if cmd == "S":
            print("\nEstado actual de colas:")
            print(sistema.estado())
            print()
            continue

        if cmd == "C":  # llegada
            ticket = sistema.llegada(servicio)
            print(f"→ Llegada registrada: Servicio {servicio} - Turno {ticket}")

        elif cmd == "A":  # atender
            ticket = sistema.atender(servicio)
            if ticket is None:
                print(f"→ No hay clientes en la cola del servicio {servicio}.")
            else:
                print(f"→ Atendiendo Servicio {servicio}: Turno {ticket}")

    print("Programa finalizado.")

if __name__ == "__main__":
    main()