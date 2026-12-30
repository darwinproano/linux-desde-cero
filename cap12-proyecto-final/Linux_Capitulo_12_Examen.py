#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Conocimiento IT | Linux desde cero - examen final de repaso.
Python 3.8+; biblioteca estándar, sin conexión ni dependencias externas.
Ejecutar: python3 Linux_Capitulo_12_Examen.py
Límite predeterminado: 30 minutos. Alternativa: --minutes 15.
El informe local es una constancia de autoevaluación, no una certificación oficial.
"""
import argparse
from datetime import datetime
from pathlib import Path
import math
import os
import random
import signal
import sys
import textwrap
import time
import uuid

DOMAIN_NAMES = {
    "fund": "Fundamentos, terminal y archivos",
    "perm": "Usuarios, grupos y permisos",
    "admin": "Paquetes, procesos y servicios",
    "net": "Redes y almacenamiento",
    "sec": "Seguridad y automatización",
}
PASS = 70
DEFAULT_MINUTES = 30
BANK = []


def mc(domain, stem, correct, wrong, reason):
    BANK.append({"domain": domain, "kind": "MC", "stem": stem,
                 "correct": correct, "options": [correct] + list(wrong),
                 "reason": reason})


def vf(domain, stem, correct, reason):
    BANK.append({"domain": domain, "kind": "VF", "stem": stem,
                 "correct": "Verdadero" if correct else "Falso",
                 "options": ["Verdadero", "Falso"], "reason": reason})


# 01-10 | Fundamentos, terminal y archivos
mc("fund", "En la terminal estás en /home/ana/documentos. ¿Qué resultado aproximado esperas después de ejecutar cd .. y luego pwd?",
   "/home/ana", ["/", "/home/ana/documentos", "/etc"], "El componente .. representa el directorio padre.")
vf("fund", "En Linux, /home/Ana y /home/ana pueden ser rutas diferentes en un sistema de archivos sensible a mayúsculas.", True,
   "La distinción de mayúsculas y minúsculas es habitual en ext4.")
mc("fund", "Quieres identificar la distribución instalada sin asumir que es Ubuntu. ¿Qué archivo puedes consultar?",
   "/etc/os-release", ["/etc/hosts", "/proc/cpuinfo", "/etc/fstab"], "/etc/os-release contiene la identificación del sistema operativo.")
mc("fund", "¿Qué instrucción muestra solo el nombre del equipo en el que ejecutas la terminal?",
   "hostname", ["pwd", "whoami", "df -h"], "hostname consulta el nombre de host.")
vf("fund", "Un archivo llamado .notas.txt se muestra por defecto con ls sin opciones.", False,
   "Los nombres que comienzan con punto se omiten habitualmente; usa ls -a para incluirlos.")
mc("fund", "Debes crear la ruta proyectos/linux/evidencias aunque proyectos todavía no exista. ¿Qué comando lo permite?",
   "mkdir -p proyectos/linux/evidencias", ["touch proyectos/linux/evidencias", "cd proyectos/linux/evidencias", "ls proyectos/linux/evidencias"],
   "mkdir -p crea directorios padres necesarios.")
mc("fund", "Quieres consultar un manual sin Internet. ¿Qué comando usarías para conocer las opciones de cp?",
   "man cp", ["cp man", "find cp", "pwd cp"], "man consulta las páginas de manual instaladas, si están disponibles.")
vf("fund", "cp copia un archivo a otra ubicación sin eliminar por defecto el archivo de origen.", True,
   "cp realiza una copia; mv cambia la ubicación o nombre.")
mc("fund", "Necesitas localizar las líneas que incluyen la palabra ERROR dentro de registro.txt. ¿Qué comando elegirías?",
   "grep 'ERROR' registro.txt", ["mkdir ERROR registro.txt", "chmod ERROR registro.txt", "df ERROR registro.txt"],
   "grep selecciona líneas que coinciden con un patrón.")
vf("fund", "Utilizar una ruta absoluta que empieza por / elimina la dependencia del directorio de trabajo actual.", True,
   "La resolución empieza desde la raíz del árbol de directorios.")

# 11-20 | Usuarios, grupos y permisos
mc("perm", "¿Qué comando muestra el UID, GID y grupos de la cuenta actual?",
   "id", ["uname -r", "hostname", "free -h"], "id muestra los identificadores y grupos del usuario.")
vf("perm", "El UID 0 se asocia tradicionalmente a root y privilegios administrativos amplios.", True,
   "El identificador cero tiene un significado privilegiado en Linux.")
mc("perm", "Un archivo muestra -rw-r--r--. ¿Qué puede hacer su grupo según los bits de modo?",
   "Leerlo", ["Modificarlo y ejecutarlo", "Ejecutarlo exclusivamente", "Nada"], "El segundo triplete r-- corresponde al grupo.")
mc("perm", "Quieres añadir al propietario el permiso de ejecución sin cambiar los demás bits. ¿Qué orden corresponde?",
   "chmod u+x herramienta.sh", ["chmod g+x herramienta.sh", "chmod o+x herramienta.sh", "chmod a-x herramienta.sh"],
   "u+x añade ejecución a la clase propietario.")
vf("perm", "El modo 640 concede escritura a todos los usuarios.", False,
   "640 significa rw- para propietario, r-- para grupo y --- para otros.")
mc("perm", "El administrador necesita modificar el grupo propietario de un archivo. ¿Qué herramienta es específica para esa tarea?",
   "chgrp", ["passwd", "ping", "mkdir"], "chgrp cambia el grupo propietario cuando la cuenta está autorizada.")
vf("perm", "Pertenecer a un grupo ordinario concede automáticamente los mismos privilegios que root.", False,
   "Los grupos ordinarios no otorgan por sí solos privilegios administrativos globales.")
mc("perm", "¿Qué permiso de un directorio permite recorrerlo para acceder a una entrada conocida, si el resto de permisos lo permite?",
   "x", ["r exclusivamente", "w exclusivamente", "Ninguno"], "El bit de ejecución en un directorio permite su búsqueda o recorrido.")
mc("perm", "Para revisar qué comandos permite la política de sudo para tu cuenta, ¿qué comando es apropiado?",
   "sudo -l", ["sudo -k", "ls -l", "apt list"], "sudo -l lista privilegios autorizados del usuario.")
vf("perm", "La máscara umask establece restricciones al crear archivos nuevos y no modifica retroactivamente los ya creados.", True,
   "umask interviene en los permisos de creación.")

# 21-30 | Paquetes, procesos y servicios
mc("admin", "En Ubuntu quieres conocer la versión instalada y candidata de un paquete llamado tree. ¿Qué consulta usarías?",
   "apt-cache policy tree", ["apt purge tree", "chmod tree", "systemctl enable tree"], "apt-cache policy informa de versiones y prioridades disponibles.")
vf("admin", "Una dependencia de software es un componente del que otro paquete puede necesitar para funcionar.", True,
   "El gestor de paquetes resuelve las dependencias declaradas.")
mc("admin", "Tienes un .deb local confiable y quieres que APT pueda resolver sus dependencias desde repositorios. ¿Qué sintaxis usarías?",
   "sudo apt install ./paquete.deb", ["sudo chmod ./paquete.deb", "sudo apt update ./paquete.deb", "sudo systemctl start ./paquete.deb"],
   "APT acepta un archivo local indicado con ./ y puede resolver dependencias disponibles.")
mc("admin", "¿Qué consulta muestra los archivos instalados por un paquete Debian como bash?",
   "dpkg -L bash", ["dpkg -i bash", "lsblk bash", "ip route bash"], "dpkg -L enumera las rutas registradas para el paquete.")
vf("admin", "apt purge puede eliminar archivos de configuración gestionados por el paquete, además del paquete, pero no garantiza borrar los datos del usuario.", True,
   "purge retira la configuración administrada por el paquete.")
mc("admin", "Quieres observar de forma interactiva CPU, memoria y procesos en ejecución. ¿Qué comando es adecuado?",
   "top", ["touch", "cat /etc/hosts", "mkdir -p"], "top presenta una vista dinámica del sistema.")
mc("admin", "Un proceso de prueba tiene PID identificado y quieres solicitarle que termine ordenadamente. ¿Qué señal se suele intentar primero?",
   "SIGTERM", ["SIGKILL", "SIGSTOP", "SIGCONT"], "SIGTERM permite al proceso responder y realizar limpieza, si la maneja.")
vf("admin", "El PID es un identificador del proceso y puede reutilizarse después de que ese proceso termine.", True,
   "Debes verificar la identidad antes de enviar señales.")
mc("admin", "¿Qué comando consulta si una unidad de servicio está configurada para iniciar automáticamente?",
   "systemctl is-enabled nombre.service", ["systemctl stop nombre.service", "systemctl restart nombre.service", "ps -ef nombre.service"],
   "is-enabled consulta la configuración de habilitación, no el estado actual.")
vf("admin", "systemctl restart siempre es equivalente a consultar el estado de una unidad sin cambiarlo.", False,
   "restart intenta detener e iniciar la unidad y puede interrumpir un servicio.")

# 31-40 | Redes y almacenamiento
mc("net", "¿Qué comando muestra las direcciones IPv4 e IPv6 de las interfaces de forma breve?",
   "ip -br addr", ["ip route", "df -h", "ls -a"], "ip -br addr resume direcciones y estado de interfaces.")
vf("net", "DHCP puede entregar automáticamente dirección IP, prefijo y otros parámetros de red según su configuración.", True,
   "DHCP automatiza la asignación de parámetros de red.")
mc("net", "La entrada default via 192.168.1.1 indica habitualmente:",
   "La ruta usada cuando no hay una ruta más específica", ["El usuario administrador", "El servidor DNS obligatorio", "Un punto de montaje"],
   "La ruta predeterminada tiene el prefijo menos específico.")
mc("net", "Un nombre local está registrado en /etc/hosts. ¿Qué herramienta consulta la resolución mediante los mecanismos de nombres configurados?",
   "getent hosts nombre", ["chmod nombre", "fdisk nombre", "kill nombre"], "getent consulta bases del Name Service Switch, incluyendo hosts.")
vf("net", "Si ping falla, podemos concluir siempre que el destino está apagado.", False,
   "ICMP puede estar filtrado o existir otros problemas de conectividad.")
mc("net", "¿Qué comando permite consultar conexiones y sockets TCP en escucha sin modificar los servicios?",
   "ss -lnt", ["ip -br addr", "apt list --installed", "df -h"], "ss -lnt lista sockets TCP en escucha con direcciones numéricas.")
mc("net", "Necesitas revisar qué sistema de archivos contiene una ruta y su capacidad total y disponible. ¿Qué comando corresponde?",
   "df -h /home", ["du -sh /home", "whoami", "hostname"], "df consulta estadísticas del sistema de archivos montado que contiene la ruta.")
vf("net", "Un sistema de archivos puede haberse montado sobre un directorio y ocultar temporalmente las entradas que ya contenía.", True,
   "Un montaje superpuesto oculta las entradas subyacentes hasta desmontarlo.")
mc("net", "¿Qué comando muestra UUID, tipo de sistema de archivos y puntos de montaje de los dispositivos de bloques?",
   "lsblk -f", ["ls -a", "ps -ef", "ip neigh"], "lsblk -f muestra información de sistemas de archivos.")
vf("net", "La función de /etc/fstab es registrar las contraseñas de inicio de sesión de los usuarios.", False,
   "fstab describe sistemas de archivos y opciones de montaje.")

# 41-50 | Seguridad y automatización
mc("sec", "Una persona cambió un archivo de configuración sin autorización. ¿Qué propiedad de seguridad resulta afectada directamente?",
   "Integridad", ["Capacidad de almacenamiento", "Resolución DNS", "Latencia de red"], "La integridad protege la exactitud y los cambios autorizados.")
vf("sec", "Un puerto abierto demuestra por sí solo que el equipo ha sido comprometido.", False,
   "Un puerto puede pertenecer a un servicio legítimo; se requiere más evidencia.")
mc("sec", "Un servicio SSH debe ser accesible únicamente desde una red administrativa. ¿Qué control ayuda a limitar el origen de las conexiones?",
   "Reglas de firewall con origen autorizado", ["Aumentar el tamaño de la RAM", "Cambiar el nombre de todos los archivos", "Conceder permiso 777"],
   "El filtrado de red permite restringir orígenes y puertos.")
mc("sec", "¿Qué comando consulta mensajes del arranque actual para una investigación inicial con systemd?",
   "journalctl -b", ["apt list --installed", "lsblk -f", "whoami"], "journalctl -b filtra los mensajes del arranque actual. Las otras consultas no muestran el diario.")
vf("sec", "La huella SHA-256 de una copia de seguridad demuestra por sí sola que puede restaurarse completamente.", False,
   "Una huella compara bytes; la recuperación requiere pruebas adicionales.")
mc("sec", "Un script Bash recibe exactamente dos argumentos. ¿Qué expresión permite consultar la cantidad?",
   "$#", ["$0", "$HOME", "$?"], "$# contiene el número de parámetros posicionales.")
mc("sec", "Quieres guardar un registro sin sobrescribir las líneas anteriores. ¿Qué redirección utilizas?",
   ">> registro.txt", ["> registro.txt", "< registro.txt", "| registro.txt"], ">> abre el archivo en modo de adición.")
vf("sec", "bash -n ejecuta todas las operaciones del script para demostrar que sus rutas y permisos funcionan.", False,
   "bash -n comprueba sintaxis sin ejecutar el cuerpo.")
mc("sec", "¿Qué código indica éxito según la convención de estado de salida habitual en Unix?",
   "0", ["1", "2", "127"], "El valor cero representa éxito; los demás valores tienen significados definidos por los programas.")
vf("sec", "Una tarea automática debe comprobarse después de programarla, incluso si el script funcionó manualmente.", True,
   "El entorno, permisos y rutas del planificador pueden diferir de la sesión manual.")


def make_exam(rng=None):
    """Mezcla 50 preguntas únicas y las opciones de selección múltiple."""
    rng = rng if rng is not None else random.SystemRandom()
    assert len(BANK) == 50 and len({q["stem"] for q in BANK}) == 50
    exam = []
    for q in BANK:
        item = dict(q)
        item["options"] = list(q["options"])
        if q["kind"] == "MC":
            rng.shuffle(item["options"])
        exam.append(item)
    rng.shuffle(exam)
    return exam


def summarize(results):
    totals = {d: [0, 0] for d in DOMAIN_NAMES}
    for q, answer in results:
        totals[q["domain"]][1] += 1
        totals[q["domain"]][0] += answer == q["correct"]
    correct = sum(v[0] for v in totals.values())
    count = len(results)
    score = round(100 * correct / count) if count else 0
    return correct, count, score, totals


def pdf_string(s):
    # PDF WinAnsi: ASCII seguro con escapes octales para acentos y caracteres especiales.
    raw = str(s).encode("cp1252", errors="replace")
    return "(" + "".join(chr(b) if 32 <= b <= 126 and b not in (40, 41, 92)
                         else "\\%03o" % b for b in raw) + ")"


def build_report(path, name, results, attempt, started, finished, sample=False,
                 limit_minutes=None, timed_out=False, elapsed_seconds=None):
    """PDF profesional de una página, creado solo con Python estándar."""
    correct, total, score, domains = summarize(results)
    passed = score >= PASS
    unanswered = sum(answer is None for _, answer in results)
    if total != 50:
        raise ValueError("El informe final requiere contabilizar las 50 preguntas.")
    ink = (0.09, 0.15, 0.23)
    muted = (0.28, 0.34, 0.42)
    navy = (0.07, 0.12, 0.19)
    teal = (0.11, 0.56, 0.56)
    pale = (0.91, 0.94, 0.95)
    green = (0.10, 0.43, 0.29)
    red = (0.68, 0.24, 0.18)
    white = (1, 1, 1)
    cmds = []

    def color(c, stroke=False):
        return "%.3f %.3f %.3f %s" % (*c, "RG" if stroke else "rg")

    def rect(x, y, w, h, fill):
        cmds.append(f"{color(fill)} {x:.2f} {y:.2f} {w:.2f} {h:.2f} re f")

    def line(x1, y1, x2, y2, c, width=1):
        cmds.append(f"{color(c, True)} {width} w {x1} {y1} m {x2} {y2} l S")

    def txt(x, y, s, size=11, bold=False, c=ink):
        f = "F2" if bold else "F1"
        cmds.append(f"BT {color(c)} /{f} {size} Tf 1 0 0 1 {x} {y} Tm {pdf_string(s)} Tj ET")

    # A4: 595 x 842 points. Marca propia, sin logotipos ajenos ni apariencia de certificado oficial.
    rect(0, 722, 595, 120, navy)
    rect(36, 735, 4, 67, teal)
    txt(52, 803, "CONOCIMIENTO IT", 12, True, (0.38, 0.85, 0.81))
    txt(52, 774, "Informe de resultados", 25, True, white)
    txt(52, 747, "Linux desde cero  /  Examen final de repaso", 12, False, white)
    if sample:
        txt(400, 803, "EJEMPLO FICTICIO", 10, True, white)

    txt(42, 699, "PARTICIPANTE", 9, True, muted)
    lines = textwrap.wrap(name[:100], width=28, break_long_words=True, break_on_hyphens=False)[:4]
    for i, name_line in enumerate(lines):
        txt(42, 679-i*13, name_line, 12, True)
    txt(390, 699, "IDENTIFICADOR DE INTENTO", 8.5, True, muted)
    txt(390, 679, attempt, 11, True)
    txt(390, 661, finished.strftime("%d/%m/%Y %H:%M %z"), 9, False, muted)
    line(42, 630, 553, 630, pale, 1.5)

    txt(42, 608, "NOTA FINAL DEL CURSO", 10, True, muted)
    txt(42, 552, f"{score}/100", 43, True, ink)
    txt(363, 594, "RESULTADO", 9, True, muted)
    txt(363, 566, "APROBADO" if passed else "NO APROBADO", 16, True, green if passed else red)
    if limit_minutes is not None:
        txt(363, 548, "Tiempo agotado" if timed_out else "Examen completado", 9, False, muted)
    txt(42, 531, f"{correct} respuestas correctas de {total}", 12, True)
    txt(363, 531, f"Umbral: {PASS}/100", 11, False, muted)
    rect(42, 507, 511, 12, pale)
    if score:
        rect(42, 507, 511*score/100, 12, teal)
    mark = 42+511*PASS/100
    line(mark, 503, mark, 522, ink, 1.5)
    txt(42, 488, "0", 8, False, muted)
    txt(mark-8, 488, "70", 8, True, ink)
    txt(531, 488, "100", 8, False, muted)

    txt(42, 453, "Rendimiento por área", 17, True)
    txt(42, 434, "Cada barra representa el porcentaje de respuestas correctas del área.", 10, False, muted)
    y = 403
    for domain, label in DOMAIN_NAMES.items():
        good, n = domains[domain]
        pct = round(100*good/n) if n else 0
        txt(42, y, label, 10.5, True)
        txt(470, y, f"{good}/{n}  ({pct}%)", 10, False, ink)
        rect(42, y-16, 511, 7, pale)
        if pct:
            rect(42, y-16, 511*pct/100, 7, teal)
        y -= 48

    elapsed = max(0, int((finished-started).total_seconds() if elapsed_seconds is None else elapsed_seconds))
    mins, secs = divmod(elapsed, 60)
    txt(42, 145, "Siguiente paso", 12, True)
    minimum = min(v[0]/v[1] for v in domains.values())
    weakest = [DOMAIN_NAMES[k] for k, v in domains.items() if v[0]/v[1] == minimum]
    if all(v[0] == v[1] for v in domains.values()):
        msg = "Repasa tus apuntes y completa el proyecto integrador en una VM."
    else:
        msg = "Refuerza: " + "; ".join(weakest) + ". Repite la práctica correspondiente."
    for i, ln in enumerate(textwrap.wrap(msg, width=94)[:3]):
        txt(42, 129-i*12, ln, 9, False, muted)
    line(42, 86, 553, 86, pale)
    if limit_minutes is None:
        txt(42, 70, f"Tiempo de evaluación: {mins} min {secs} s  |  50 preguntas, 2 puntos cada una.", 9, False, muted)
    else:
        txt(42, 70, f"Tiempo: {mins} min {secs} s de {limit_minutes} min  |  Respondidas: {total-unanswered}/{total}  |  Sin responder: {unanswered}", 9, False, muted)
    txt(42, 55, "Autoevaluación local de Conocimiento IT. No es una certificación oficial ni un examen supervisado.", 8.5, False, muted)
    txt(42, 40, "La nota corresponde exclusivamente a este examen; el proyecto y la evaluación escrita son independientes.", 8.5, False, muted)

    stream = "\n".join(cmds).encode("ascii")
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 4 0 R /F2 5 0 R >> >> /Contents 6 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>",
        b"<< /Length %d >>\nstream\n" % len(stream)+stream+b"\nendstream",
        b"<< /Title (Linux desde cero - Informe de resultados) /Author (Conocimiento IT) >>",
    ]
    doc = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for i, obj in enumerate(objects, 1):
        offsets.append(len(doc))
        doc.extend(f"{i} 0 obj\n".encode("ascii")+obj+b"\nendobj\n")
    xref = len(doc)
    doc.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode("ascii"))
    for off in offsets[1:]:
        doc.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    doc.extend(f"trailer\n<< /Size {len(offsets)} /Root 1 0 R /Info 7 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode("ascii"))
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as f:
        f.write(doc)
    return path


def ask_question(q, number, total, reader=input, writer=print):
    writer(f"\n[{number:02d}/{total}] {q['stem']}")
    if q["kind"] == "VF":
        writer("  V) Verdadero\n  F) Falso")
        mapping = {"V": "Verdadero", "F": "Falso"}
        prompt = "Respuesta (V/F): "
    else:
        letters = "ABCD"
        mapping = dict(zip(letters, q["options"]))
        for key, value in mapping.items():
            writer(f"  {key}) {value}")
        prompt = "Respuesta (A/B/C/D): "
    while True:
        answer = reader(prompt).strip().upper()
        if answer in mapping:
            return mapping[answer]
        writer("Respuesta no válida. Usa una de las opciones indicadas.")



class ExamTimeout(Exception):
    """El límite global del examen ha vencido."""


def remaining_text(deadline):
    remaining = max(0, math.ceil(deadline - time.monotonic()))
    minutes, seconds = divmod(remaining, 60)
    return f"{minutes:02d}:{seconds:02d}"


def timed_input(prompt, deadline):
    """Lee una respuesta sin dejar que la espera sobrepase el límite."""
    if time.monotonic() >= deadline:
        raise ExamTimeout
    if os.name != "nt":
        # En Linux y macOS, SIGALRM interrumpe input() aunque nadie pulse Enter.
        answer = input(prompt)
    else:
        # En Windows se consulta la consola sin bloquear el hilo principal.
        import msvcrt
        print(prompt, end="", flush=True)
        chars = []
        while time.monotonic() < deadline:
            if not msvcrt.kbhit():
                time.sleep(0.025)
                continue
            key = msvcrt.getwch()
            if key in ("\r", "\n"):
                print()
                break
            if key == "\x03":
                raise KeyboardInterrupt
            if key in ("\x00", "\xe0"):
                msvcrt.getwch()  # descarta teclas especiales
                continue
            if key == "\b":
                if chars:
                    chars.pop()
                    print("\b \b", end="", flush=True)
                continue
            if key.isprintable():
                chars.append(key)
                print(key, end="", flush=True)
        else:
            raise ExamTimeout
        answer = "".join(chars)
    if time.monotonic() >= deadline:
        raise ExamTimeout
    return answer


def run_timed_exam(exam, limit_seconds):
    """Cronómetro global monotónico; al vencer, las no contestadas valen cero."""
    results = []
    expired = False
    begin = time.monotonic()
    deadline = begin + limit_seconds
    previous_handler = None

    def alarm_handler(signum, frame):
        raise ExamTimeout

    try:
        if os.name != "nt":
            previous_handler = signal.signal(signal.SIGALRM, alarm_handler)
            signal.setitimer(signal.ITIMER_REAL, max(0.000001, deadline-time.monotonic()))
        for i, q in enumerate(exam, 1):
            if time.monotonic() >= deadline:
                raise ExamTimeout
            remaining = remaining_text(deadline)
            print(f"\nTiempo restante: {remaining}", flush=True)
            answer = ask_question(q, i, len(exam),
                                  reader=lambda prompt: timed_input(prompt, deadline))
            if time.monotonic() >= deadline:
                raise ExamTimeout
            results.append((q, answer))
    except ExamTimeout:
        expired = len(results) < len(exam)
    finally:
        if previous_handler is not None:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, previous_handler)
    elapsed = min(limit_seconds, max(0, time.monotonic() - begin))
    if expired:
        elapsed = limit_seconds
        print("\n¡Tiempo agotado! Se cierra el examen y se califican las respuestas registradas.")
    results.extend((q, None) for q in exam[len(results):])
    return results, expired, elapsed


def valid_minutes(value):
    try:
        result = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("Indica un número entero de minutos.")
    if not 1 <= result <= 120:
        raise argparse.ArgumentTypeError("El tiempo debe estar entre 1 y 120 minutos.")
    return result


def main():
    parser = argparse.ArgumentParser(description="Examen final de Linux desde cero - Conocimiento IT")
    parser.add_argument("--output-dir", type=Path, default=Path.cwd()/"Resultados_CIT",
                        help="Carpeta para el PDF de resultados (predeterminada: Resultados_CIT).")
    parser.add_argument("--minutes", type=valid_minutes, default=DEFAULT_MINUTES,
                        help="Límite global en minutos (predeterminado: 30; reto rápido: 15).")
    args = parser.parse_args()
    if os.name == "nt" and not sys.stdin.isatty():
        parser.error("En Windows, ejecuta el examen desde una consola interactiva.")
    print("="*66)
    print("CONOCIMIENTO IT | LINUX DESDE CERO")
    print("EXAMEN FINAL DE REPASO")
    print("50 preguntas: selección múltiple y verdadero/falso.")
    print(f"Tiempo máximo: {args.minutes} minutos. El cronómetro inicia tras pulsar Enter para comenzar.")
    print("Al agotarse el tiempo, las preguntas sin contestar valen cero.")
    print(f"2 puntos por pregunta; aprobación sugerida: {PASS}/100.")
    print("El PDF se genera al terminar. No es una certificación oficial.")
    print("="*66)
    try:
        while True:
            name = " ".join(input("Nombre y apellido: ").split())
            if 1 <= len(name) <= 100:
                break
            print("Ingresa un nombre válido de hasta 100 caracteres.")
        exam = make_exam()
        input("Pulsa Enter para comenzar el examen...")
        started = datetime.now().astimezone()
        results, timed_out, elapsed = run_timed_exam(exam, args.minutes * 60)
    except (EOFError, KeyboardInterrupt):
        print("\nEvaluación interrumpida; no se generó una calificación final.", file=sys.stderr)
        return 1
    finished = datetime.now().astimezone()
    attempt = uuid.uuid4().hex[:12].upper()
    correct, total, score, domains = summarize(results)
    print("\n" + "="*66)
    print(f"NOTA FINAL: {score}/100  |  ACIERTOS: {correct}/{total}")
    unanswered = sum(answer is None for _, answer in results)
    mins, secs = divmod(int(elapsed), 60)
    print(f"TIEMPO: {mins:02d}:{secs:02d} de {args.minutes:02d}:00  |  RESPONDIDAS: {total-unanswered}/{total}  |  SIN RESPONDER: {unanswered}")
    print("CIERRE: " + ("TIEMPO AGOTADO" if timed_out else "EXAMEN COMPLETADO"))
    print("RESULTADO: " + ("APROBADO" if score >= PASS else "NO APROBADO"))
    for key, (good, n) in domains.items():
        print(f"  {DOMAIN_NAMES[key]}: {good}/{n}")
    filename = f"CIT_Linux_Resultado_{finished:%Y%m%d_%H%M%S}_{attempt}.pdf"
    report = args.output_dir / filename
    try:
        build_report(report, name, results, attempt, started, finished,
                     limit_minutes=args.minutes, timed_out=timed_out, elapsed_seconds=elapsed)
        print(f"\nPDF generado: {report.resolve()}")
    except OSError as exc:
        print(f"\nNo se pudo guardar el PDF: {exc}", file=sys.stderr)
        print("La nota mostrada sigue siendo válida como resultado de esta sesión.")
        return 2
    # Al vencer el plazo, no se vuelve a solicitar entrada después de cerrar el examen.
    if timed_out:
        return 0
    try:
        review = input("\n¿Revisar las respuestas incorrectas? (S/N): ").strip().upper()
        if review == "S":
            if correct == total:
                print("¡Todas las respuestas son correctas!")
            for i, (q, answer) in enumerate(results, 1):
                if answer != q["correct"]:
                    print(f"\n{i:02d}. {q['stem']}\n    Tu respuesta: {answer}\n    Correcta: {q['correct']}\n    {q['reason']}")
    except (EOFError, KeyboardInterrupt):
        pass  # La evaluación y su PDF ya están finalizados.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
