# Instalacion de DDLC-MDD.ZLIVE.ZABA

Esta mod instala el doblaje/demo de Zlive sobre Doki Doki Literature Club o sobre el DDLC Mod Template 2.0 de Bronya Rand.

## Archivos obligatorios

El mod necesita estos tres archivos `.rpa`:

- `audio.rpa`
- `fonts.rpa`
- `images.rpa`

> **IMPORTANTE:** deben ser los archivos `.rpa` incluidos en el **demo del mod de doblaje de Zlive**. **No uses los `.rpa` originales de DDLC base**. Los nombres pueden ser iguales, pero los recursos de DDLC base no contienen los recursos necesarios de este mod.

Los `.rpa` no estan incluidos en el repositorio Git. Si ya existe un `audio.rpa`, `fonts.rpa` o `images.rpa` en la carpeta `game`, sustituyelos por los obtenidos del demo de Zlive.

El repositorio si incluye:

- los scripts del mod en `game/mod_assets/scripts/`;
- las voces localizadas en `game/mod_assets/va/`;
- las imagenes extra y el icono del mod en `game/mod_assets/`;
- las definiciones, pantallas, menus y codigo del template en el resto de `game/`.

## Requisitos

- PC con Doki Doki Literature Club original para una instalacion pura.
- La version para PC de DDLC.
- El demo del mod de doblaje de Zlive.
- Ren'Py 8 para usar el Mod Template.

No es necesario instalar el mod en Android para seguir estos pasos.

---

## Metodo 1: Instalar sobre DDLC puro

Usa este metodo si quieres ejecutar el mod desde una instalacion normal de DDLC.

1. Haz una copia de seguridad de tu carpeta completa de DDLC.
2. Entra en la carpeta de DDLC y localiza su carpeta `game`.
3. Conserva una copia limpia de los `.rpa` originales de DDLC, pero no los uses para sustituir los archivos de Zlive.
4. Copia el contenido completo de la carpeta `game` de este repositorio dentro de la carpeta `game` de DDLC.
5. Extrae del demo de Zlive los archivos:
   - `audio.rpa`
   - `fonts.rpa`
   - `images.rpa`
6. Coloca esos tres archivos dentro de la carpeta `game` de DDLC, sustituyendo cualquier archivo con el mismo nombre.
7. No copies `.rpyc` viejos desde otra instalacion ni archivos guardados para otra version.
8. Ejecuta el juego con el ejecutable principal de DDLC o con `DDLC.exe`/`DDLC.sh`, segun tu plataforma.

Ejemplo de estructura final:

```text
DDLC/
├── DDLC.exe
└── game/
    ├── audio.rpa          <- demo de Zlive
    ├── fonts.rpa          <- demo de Zlive
    ├── images.rpa         <- demo de Zlive
    ├── mod_assets/
    ├── definitions/
    ├── act_two/
    ├── poem_responses/
    ├── core/
    ├── options.rpy
    ├── script.rpy
    └── screens.rpy
```

Si el juego encuentra archivos antiguos o mezclados, realiza una copia limpia de DDLC y repite la instalacion desde esa copia.

---

## Metodo 2: Instalar con el Mod Template 2.0 de Bronya

Usa este metodo si vas a desarrollar, probar o compilar el mod con el DDLC Mod Template.

1. Instala Ren'Py 8 y abre el Lanzador de Ren'Py.
2. Coloca este proyecto como una carpeta dentro de la carpeta de proyectos del SDK de Ren'Py.
3. Extrae del demo del mod de doblaje de Zlive los archivos:
   - `audio.rpa`
   - `fonts.rpa`
   - `images.rpa`
4. Copia esos tres `.rpa` dentro de `game/`.
5. Confirma que `game/mod_assets/va/` contiene las voces del mod.
6. En el Lanzador de Ren'Py, selecciona el proyecto.
7. Pulsa **Launch Project** para iniciarlo.

No sustituyas los archivos por los `.rpa` descargados o extraidos de la instalacion normal de DDLC.

Ejemplo:

```text
RenPy/
└── proyectos/
    └── DDLC-MDD-ZLIVE/
        └── game/
            ├── audio.rpa
            ├── fonts.rpa
            ├── images.rpa
            └── mod_assets/
```

## Distribucion

Al compilar desde Ren'Py:

1. Abre **Build Distributions**.
2. Genera el paquete **Renpy8-DDLCMod**.
3. No empaquetes los `.rpa` base de DDLC ni los `.rpa` originales extraidos de DDLC.

Las distribuciones estan configuradas para excluir los recursos base de DDLC. Los usuarios siguen necesitando el juego original y los `.rpa` correspondientes del demo de Zlive segun las instrucciones de lanzamiento.

## Solucion rapida de problemas

- **Falta `DDLCRPAsMissing` o el juego no inicia:** coloca los tres `.rpa` del demo de Zlive en `game/`.
- **El nombre de los personajes aparece mal o faltan voces:** comprueba `game/mod_assets/va/` y borra unicamente archivos `.rpyc` antiguos para permitir recompilar.
- **Faltan fondos, imagenes o interfaz:** confirma que no se reemplazo `images.rpa` por el archivo de DDLC base.
- **Faltan menus o sonidos:** confirma `audio.rpa` y `fonts.rpa` procedentes del demo de Zlive.
- **El juego inicia con archivos viejos:** elimina los `.rpyc` generados del proyecto o haz una copia limpia de DDLC y reinstala el mod.
