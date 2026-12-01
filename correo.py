from flask_mail import Message
from flask import current_app
from reportes import generar_pdf_docente
from models import Ciclo
import logging


def enviar_correo_docente(docente, ciclo_id):
    """
    Envía un correo al docente con su horario PDF adjunto y las políticas de la facultad.
    Returns: (success: bool, mensaje: str)
    """
    try:
        ciclo = Ciclo.query.get(ciclo_id)
        if not ciclo:
            return False, f"Ciclo {ciclo_id} no encontrado"
        
        # Generar el PDF del horario del docente
        pdf_buffer = generar_pdf_docente(ciclo, docente)
        pdf_filename = f"horario_{docente.apellidos}_{ciclo.nombre}.pdf"
        
        # Construir el mensaje HTML
        cuerpo_html = construir_cuerpo_correo(docente, ciclo)
        
        # Crear el mensaje
        msg = Message(
            subject=f"Horario y Políticas Académicas - Ciclo {ciclo.nombre} - FACISA",
            recipients=[docente.correo],
            html=cuerpo_html
        )
        
        # Adjuntar el PDF
        pdf_buffer.seek(0)
        msg.attach(
            filename=pdf_filename,
            content_type='application/pdf',
            data=pdf_buffer.read()
        )
        
        # Enviar el correo
        mail.send(msg)
        
        return True, f"Correo enviado exitosamente a {docente.correo}"
    
    except Exception as e:
        logging.error(f"Error al enviar correo a {docente.correo}: {str(e)}")
        return False, f"Error: {str(e)}"


def construir_cuerpo_correo(docente, ciclo):
    """Construye el cuerpo HTML del correo con las políticas."""
    
    # Calcular fechas de inicio y fin según el plan del ciclo
    fechas_inicio = {
        'viernes': 'Viernes 22 de enero',
        'sabado': 'Sábado 23 de enero',
        'domingo': 'Domingo 24 de enero',
        'diario': 'Lunes 25 de enero'
    }
    
    fechas_fin = {
        'viernes': 'Viernes 18 de junio',
        'sabado': 'Sábado 19 de junio',
        'domingo': 'Domingo 20 de junio',
        'diario': 'Viernes 18 de junio'
    }
    
    html = f"""
    <div style="font-family: Arial, sans-serif; line-height: 1.6; color: #333; max-width: 800px; margin: 0 auto;">
        
        <div style="text-align: center; margin-bottom: 30px;">
            <h2 style="color: #2c3e50;">Facultad de Ciencias de la Salud - FACISA</h2>
            <h3 style="color: #3498db;">Universidad Galileo</h3>
        </div>
        
        <p>Estimado/a <strong>{docente.grado_academico or ''} {docente.nombres} {docente.apellidos}</strong>,</p>
        
        <p>Es un placer saludarle y desearle éxito en sus actividades. Como parte del cuerpo docente de la Facultad de Ciencias de la Salud, reconozco el compromiso y la responsabilidad que implica formar profesionales altamente capacitados en el área de la salud.</p>
        
        <p>Por ello, le invito a desempeñar su labor como profesor universitario con excelencia, profesionalismo y apego a los principios institucionales.</p>
        
        <p>A continuación encontrará información relevante sobre las principales políticas que deberá observar durante este ciclo académico, así como el horario de clases correspondiente que encontrará <strong>al final de este correo como archivo PDF adjunto</strong>.</p>
        
        <hr style="border: 2px solid #3498db; margin: 30px 0;">
        
        <h2 style="color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px;">Normas de Conducta y Ética Docente</h2>
        
        <p>Como docente de la Facultad de Ciencias de la Salud, es fundamental observar las siguientes normas de conducta y ética profesional durante el ejercicio de sus funciones:</p>
        
        <h3 style="color: #34495e;">a. Lenguaje y Comportamiento</h3>
        <p>No está permitido el uso de palabras soeces por parte del docente, además se debe evitar que los estudiantes utilicen dicho lenguaje en cualquier circunstancia dentro del ámbito académico, debe prevalecer un ambiente agradable y de respeto.</p>
        
        <h3 style="color: #34495e;">b. Relaciones Interpersonales</h3>
        <p>Quedan estrictamente prohibidas las situaciones de acoso y relaciones sentimentales entre profesores y estudiantes, manteniendo siempre un ambiente profesional y de respeto mutuo.</p>
        
        <h3 style="color: #34495e;">c. Servicios Académicos y Económicos</h3>
        <p>No se autoriza impartir clases particulares ni realizar cobros a los estudiantes por ningún concepto. Asimismo, los docentes no pueden vender materiales o libros a los estudiantes.</p>
        
        <h3 style="color: #34495e;">d. Actividades Sociales, Convivios y prácticas fuera de la U.</h3>
        <p>No está permitido organizar ni realizar convivios dentro de las aulas, además, las prácticas fuera de la universidad, no se deben transformar en reuniones sociales donde se consuman bebidas alcohólicas ni ningún tipo de sustancias psicoactivas.</p>
        
        <h3 style="color: #34495e;">e. Actitudes y Normas Institucionales</h3>
        <p>Como miembro del equipo docente, debe evitar actitudes de rebeldía de los estudiantes. Es imprescindible aplicar en todo momento las normas y procedimientos establecidos en el Reglamento de la Universidad.</p>
        
        <hr style="border: 2px solid #3498db; margin: 30px 0;">
        
        <h2 style="color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px;">Políticas, procedimientos generales y cursos asignados</h2>
        
        <p>Los programas de curso deben publicarse en el GES a más tardar el <strong>9 de Julio de 2,026</strong>, los cursos están registrados en el GES.</p>
        
        <h3 style="color: #34495e;">Pasos para publicar el programa en el GES:</h3>
        <ol>
            <li>Ingresar a cursos actuales</li>
            <li>Seleccionar el curso (aparece en azul)</li>
            <li>Información de clase</li>
            <li>Agregar</li>
            <li>Examinar (buscar la ubicación del programa en su disco duro, abrir)</li>
            <li>Aceptar, y esperar a que el reloj de arena indique que está terminado el proceso.</li>
        </ol>
        
        <h3 style="color: #34495e;">Reuniones de docentes:</h3>
        <p>La asistencia a las reuniones convocadas es obligatoria, ya que en ellas se comunica información relevante para el ejercicio profesional. Dichas reuniones pueden programarse tanto dentro como fuera del horario de clases.</p>
        
        <h3 style="color: #34495e;">Ponderación de cursos virtuales:</h3>
        <p>Debido a que los cursos se desarrollan en modalidad virtual, es fundamental preservar la calidad académica, así como velar por la regularidad en la asistencia, la atención y la participación activa del estudiantado a lo largo del semestre. Por ello, la ponderación del curso será la siguiente:</p>
        
        <p><strong>100 puntos de zona distribuidos de la siguiente forma:</strong></p>
        <ul>
            <li><strong>40 puntos:</strong> divididos en 4 exámenes parciales de 10 puntos cada uno</li>
            <li><strong>30 puntos:</strong> divididos en tareas, participación en clase, discusión de casos, gamificación y otras actividades que considere necesarias para reforzar los conocimientos del curso. (limitar al mínimo las exposiciones de los estudiantes)</li>
            <li><strong>30 puntos de examen final</strong></li>
        </ul>
        
        <p>Esto le permitirá tener muchas actividades con puntos durante las clases y que las mismas sean lo más interesantes y dinámicas posible, evite que sean aburridas.</p>
        
        <p>Las clases solo pueden impartirse utilizando la plataforma que proporciona la Universidad, debe dejar grabada cada clase para posteriores consultas de los estudiantes.</p>
        
        <h3 style="color: #34495e;">Ponderación de cursos presenciales:</h3>
        <p>Los cursos presenciales tendrán componentes teóricos y cuando corresponda de laboratorios, y actividades en clase, por lo que la ponderación deberá ser:</p>
        
        <p><strong>100 puntos de zona distribuidos de la siguiente forma:</strong></p>
        <ul>
            <li><strong>40 puntos:</strong> 4 exámenes parciales de 10 puntos cada uno</li>
            <li><strong>25 puntos:</strong> Laboratorios presenciales, si su curso no tiene clases de laboratorio. Si el curso no tiene clases de laboratorio se trasladará ese valor al inciso siguiente.</li>
            <li><strong>05 puntos:</strong> Participación en clase, discusión de casos, gamificación, etc. Tareas que considere necesarias para reforzar los conocimientos del curso. (limitar al mínimo las exposiciones de los estudiantes).</li>
            <li><strong>30 puntos de examen final</strong></li>
        </ul>
        
        <p>La ponderación del curso en el GES permite a los estudiantes revisar su avance académico durante el semestre. Es necesario ingresar los datos en el sistema puntualmente. Si tiene dudas, puede asistir a los cursos mensuales del GES o solicitar ayuda en la secretaría.</p>
        
        <h3 style="color: #34495e;">Presentación del programa de curso:</h3>
        <p>En la primera sesión, el programa debe ser expuesto a los estudiantes, quienes serán informados de que está disponible en el GES para su consulta y descarga. El documento debe incluir los objetivos generales, las metas y competencias previstas al finalizar el curso, una calendarización del contenido académico, el esquema de distribución de calificaciones (ponderación del curso) así como las fechas programadas para exámenes y entregas de tareas.</p>
        
        <h3 style="color: #34495e;">Uso del GES:</h3>
        <p>Es una herramienta muy poderosa para el apoyo de sus clases, por lo que debe utilizarlo y obtener el máximo beneficio para usted y sus alumnos.</p>
        
        <h3 style="color: #34495e;">Capacitación:</h3>
        <p>Con el fin de garantizar el uso óptimo de la herramienta GES en sus clases, es indispensable participar en las capacitaciones mensuales organizadas por la Universidad Galileo.</p>
        <p><a href="https://www.galileo.edu/page/galileo-edu-page-talleresges-materialdeapoyo/" style="color: #3498db;">https://www.galileo.edu/page/galileo-edu-page-talleresges-materialdeapoyo/</a></p>
        
        <h3 style="color: #34495e;">Biblioteca virtual:</h3>
        <p>En el portal <a href="https://docentes.galileo.edu/logIn" style="color: #3498db;">https://docentes.galileo.edu/logIn</a> se encuentra disponible la opción de biblioteca virtual. Se recomienda revisar los libros alojados en dicha plataforma y seleccionar aquellos que se adecúen al contenido del curso, integrándolos en el programa como parte de la bibliografía y material de consulta para los estudiantes. Es fundamental optimizar el uso de este recurso.</p>
        
        <p>En caso de que el libro requerido no se encuentre disponible, puede recomendarse a los estudiantes que adquieran el texto en el establecimiento de su preferencia. Es importante destacar que está prohibido que los docentes vendan libros o condicionen la compra en sitios específicos. Asimismo, no está permitido otorgar puntos por la adquisición del libro.</p>
        
        <p><strong>Links para registrarse a Biblioteca Virtual, Video y tutorial:</strong></p>
        <ul>
            <li><a href="https://www.youtube.com/watch?v=vDtks1dg27Y0" style="color: #3498db;">https://www.youtube.com/watch?v=vDtks1dg27Y0</a></li>
            <li><a href="https://tutorialesitg.galileo.edu/manual/bibliotecavirtualefacisa" style="color: #3498db;">https://tutorialesitg.galileo.edu/manual/bibliotecavirtualefacisa</a></li>
        </ul>
        
        <h3 style="color: #34495e;">Trabajos de investigación:</h3>
        <p>Es indispensable fomentar la investigación en todos los cursos y semestres. Se recomienda aplicar las Normas APA, asegurándose de que el estudiantado las estudie y domine. La estructura mínima de los trabajos de investigación debe incluir: carátula, introducción, objetivo general, objetivos específicos, desarrollo del tema, conclusiones, resumen o comentario personal, bibliografía y anexos. Es obligatorio presentar citas bibliográficas en cada trabajo conforme a las Normas APA. Si requiere capacitación sobre estas normas, por favor comuníquese para solicitarla.</p>
        
        <h3 style="color: #34495e;">Actualización de datos:</h3>
        <p>Por favor, ingrese al siguiente enlace: <a href="https://docentes.galileo.edu/logIn" style="color: #3498db;">https://docentes.galileo.edu/logIn</a> en la sección Perfil y Currículum es necesario actualizar toda su información personal y adjuntar copias digitales de sus títulos académicos. En caso de que su nombre en GES esté precedido por "Sr." o "Sra.", esto indica que su información aún no ha sido actualizada.</p>
        
        <p>Se requiere flexibilidad con estudiantes en cursos virtuales ante posibles problemas tecnológicos o cortes de energía. Las fechas de entrega pueden modificarse; las tareas entregadas tarde tendrán un 80% del valor original, siempre que se presenten pruebas justificativas.</p>
        
        <p>Las clases deben ser en el horario establecido y ser sincrónicas para asegurar la interacción docente-estudiante. Si la clase es virtual, active la videoconferencia en el GES para grabar la sesión y permitir su consulta posterior. No se permiten traslapes de cursos; si ocurre, notifícalo inmediatamente a la secretaría.</p>
        
        <h3 style="color: #34495e;">Material de clase:</h3>
        <p>Debe colocar en el GES tareas, laboratorios y material de estudio para que los estudiantes puedan profundizar en los conocimientos del curso.</p>
        
        <h3 style="color: #34495e;">Evaluaciones virtuales:</h3>
        <p>Las evaluaciones virtuales se deben hacer por medio del GES, y siempre tenga un plan "B", por si el primero llegara a fallar, tener una segunda opción permitirá que los estudiantes puedan examinarse. Con esto se programa el examen en el GES y también una copia del mismo en un sistema alterno que sirva en casos de emergencia.</p>
        
        <p>Se debe programar además de los exámenes parciales, la evaluación de zona continua, de tal forma que los estudiantes estén trabajando activamente durante el semestre y se limite el valor de la evaluación final a un máximo de 20 puntos.</p>
        
        <h4 style="color: #34495e;">Pruebas orales por videoconferencia:</h4>
        <p>El estudiante previo a tomar el examen se debe identificar mostrando al catedrático en la cámara alguno de los siguientes documentos:</p>
        <ol type="i">
            <li>Carnet de la Universidad</li>
            <li>DPI</li>
            <li>En caso de ser menor de edad y no cuente con ninguno de los documentos mencionados anteriormente, podrá identificarse con un carnet con fotografía.</li>
        </ol>
        
        <h4 style="color: #34495e;">Pruebas escritas sincrónicas:</h4>
        <p>El estudiante se identifica con su clave de acceso para ingresar al GES y responde el examen de forma similar a un examen presencial, la clave para minimizar riesgos de que se filtre información entre el grupo de estudiantes o que puedan buscar en internet, es disponer de un gran banco de preguntas, introduciendo la opción de preguntas aleatorias y dando un tiempo razonable para cada respuesta.</p>
        <p>Deben incluirse preguntas cortas de reflexión, opinión, comprensión y explicación de procedimientos o resolución de casos. Con todo lo anterior minimizará el riesgo de copias en el examen.</p>
        
        <h3 style="color: #34495e;">Inteligencia Artificial (IA):</h3>
        <p>Es fundamental que los estudiantes adquieran una formación orientada a la vida práctica, especialmente considerando que todos pertenecen a la Facultad de Ciencias de la Salud. El uso de herramientas como Inteligencia artificial (IA) está permitido bajo la supervisión e indicaciones del docente.</p>
        
        <p>En las evaluaciones, resulta prioritario constatar los conocimientos realmente adquiridos; sin embargo, existe la posibilidad de que se utilicen recursos como la IA para responder exámenes, por ello, la Universidad Galileo pone a disposición la herramienta <strong>Proctorizer</strong>, la cual debe activarse durante el desarrollo de los exámenes en el GES y notificarse oportunamente al estudiante, a fin de evitar la anulación del examen por incumplimiento.</p>
        
        <p>En el siguiente enlace se incluye la guía de uso del sistema Proctorizer y muchas capacitaciones más:</p>
        <p><a href="https://www.galileo.edu/page/galileo-edu-page-talleresges-materialdeapoyo/" style="color: #3498db;">https://www.galileo.edu/page/galileo-edu-page-talleresges-materialdeapoyo/</a></p>
        
        <p>Si el examen es presencial o son tareas usted puede utilizar las herramientas que describo a continuación para copiar el texto y verificar si ha sido escrito por ellos o por la IA:</p>
        <ul>
            <li><strong>a)</strong> TextCortex</li>
            <li><strong>b)</strong> Copyleaks</li>
        </ul>
        <p>Existen más herramientas además de estas.</p>
        
        <hr style="border: 2px solid #3498db; margin: 30px 0;">
        
        <h2 style="color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px;">Registro y pago de su clase</h2>
        
        <h3 style="color: #34495e;">Virtual:</h3>
        <p>Debe reportar cada período de clase por medio de una captura de pantalla al WhatsApp <strong>5559-3574</strong>, esto inmediatamente después de concluida, no esperar a dar la última clase del día para reportarlas todas y menos dejarlo para otro día, ya que ello causa mucho desorden, recuerde que cada reporte representa una clase dada y sirve para el cómputo del pago de sus honorarios.</p>
        
        <h3 style="color: #34495e;">Presencial:</h3>
        <p>La mayoría de docentes ya tiene el gafete, los que se incorporan al equipo este semestre recibirán oportunamente un gafete con su fotografía, algunos datos personales, y un código de barras, cuando ingrese a cualquiera de los dos edificios de la Universidad debe hacer el siguiente procedimiento:</p>
        
        <ol type="i">
            <li>Poner su gafete bajo el lector óptico</li>
            <li>El lector escaneará el gafete y en la pantalla de la computadora aparecerá su nombre y los períodos que le corresponde impartir ese día</li>
            <li>Con el mouse marca los períodos que va a impartir</li>
            <li>Al terminar sus clases pasa de nuevo su gafete bajo el lector óptico, se despliega una pantalla y registra que ya terminó sus clases</li>
            <li>Tomar nota de que la puntualidad será muy importante: Se dará un tiempo razonable para que todos puedan registrar sus períodos al ingresar, sin embargo si se llega más de 10 minutos después de la hora de inicio del período ya no se podrá registrar por impuntualidad. De acumular 3 llegadas tarde en el mismo mes, se tomará como haber faltado a un período de clases.</li>
            <li>Tomar nota que para registrar su salida debe ser inmediatamente después de terminar sus períodos de clase, no se podrá realizar antes ya que el sistema registrará solo los períodos ya terminados.</li>
            <li>En caso de que el sistema presente fallas incluyendo falta de energía eléctrica, debe pasar registrando en la secretaría su entrada o salida.</li>
            <li>El gafete es de uso estrictamente personal</li>
            <li>Si se extravía el gafete debe dar aviso de inmediato a la secretaría de la Universidad, y la reposición tendrá un costo de Q.50.00</li>
        </ol>
        
        <h3 style="color: #34495e;">Sistema de pagos:</h3>
        <ol type="i">
            <li>Es muy importante registrar cada período de clase que haya impartido ya sea virtual o presencial, porque al final de mes se computan para tener su dato de facturación.</li>
            <li>Su dato de facturación se debe solicitar al WhatsApp 5559-3574 en horario hábil del 3 al 7 de cada mes, con ese dato debe conciliar su propio registro de períodos impartidos, de tener una diferencia reportar al mismo WhatsApp de inmediato para que se revise, si el dato está bien, debe enviar su factura dentro del mísmo período de tiempo para que se procese su pago.</li>
            <li>La entrega de cheques se realizará en las fechas comprendidas entre el 19 y 21 de cada mes, se le notificará por medio del WhatsApp el día y hora, deberá llevar su factura impresa y entregarla al momento de recoger su cheque.</li>
        </ol>
        
        <hr style="border: 2px solid #3498db; margin: 30px 0;">
        
        <h2 style="color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px;">Puntos Varios</h2>
        
        <h3 style="color: #34495e;">Conexión a proyector:</h3>
        <p>En las clases encontrará al lado de la cátedra dos cajas una con conexión para cable VGA y otra con conexión para cable HDMI para que los utilice según lo que necesite para su computadora. Debe comprar el cable para conectar la computadora a la caja.</p>
        
        <h3 style="color: #34495e;">Aire acondicionado:</h3>
        <p>Se ha colocado un dispositivo especial para purificar el aire de virus y bacterias por lo que el aire que circule en las aulas será purificado constantemente, con ello esperamos mejorar el ambiente de las clases.</p>
        <ul>
            <li>Hemos notado que algunas veces el aire acondicionado no es suficiente para enfriar el ambiente ya que el calor que genera el cuerpo humano es constante y va subiendo la temperatura, una acción que ayuda es que los estudiantes no estén con sus abrigos puestos ya que ello genera más calor.</li>
            <li>La puerta debe estar cerrada para que no se escape el aire frio que al pesar más se escapa con facilidad y solo queda el aire caliente en el ambiente.</li>
        </ul>
        
        <h3 style="color: #34495e;">Alimentos en clase:</h3>
        <p>No está permitido ingerir alimentos dentro de las aulas, por lo que le pedimos su colaboración para que los estudiantes y usted cumplan con esta política, solo se permite agua.</p>
        
        <h3 style="color: #34495e;">Llamadas telefónicas y redes sociales:</h3>
        <p>No se permite el uso de teléfono móvil para atender llamadas telefónicas y el uso de redes sociales dentro de la clase, le pedimos apoyo en que se cumpla con esta política, si alguien tiene una llamada urgente que salga al pasillo a atender la llamada y no interrumpa la clase.</p>
        
        <h3 style="color: #34495e;">Reglas para estudiantes:</h3>
        <p>Así también le pido incluir dentro del programa de cada curso las siguientes reglas para los estudiantes, que aplican según sea el caso de clases presenciales y/o virtuales:</p>
        <ol type="i">
            <li>Puntualidad al iniciar y concluir el curso</li>
            <li>Mantener apagado el micrófono para no interrumpir la clase, encenderlo únicamente cuando el alumno deba participar o hacer una pregunta.</li>
            <li>Las cámaras de los alumnos deben estar encendidas durante las clases.</li>
            <li>Solicitar a los alumnos:
                <ol type="1">
                    <li>Que tengan acceso a internet durante las clases</li>
                    <li>Que dispongan de un lugar adecuado para recibirlas y, de preferencia que reciban las clases en una computadora.</li>
                    <li>Los horarios de clases son los establecidos por la Universidad, no se variarán.</li>
                    <li>No se acepta que los estudiantes trabajen o realicen otra actividad en el mismo horario oficial en que deben recibir el curso y exámenes.</li>
                    <li>Los alumnos deben participar activamente, siempre en forma ordenada y manteniendo el respeto a los asistentes.</li>
                    <li>Los alumnos para tener derecho a exámenes deben asistir como mínimo al 80% de las clases y tener saldo cero "Q0.00" con la Universidad.</li>
                    <li>Los cursos se ganan con 61 puntos y para graduarse deben tener un promedio general mínimo de 70 puntos.</li>
                    <li>Mantenga el arreglo personal, acorde a la clase que van a recibir.</li>
                    <li>Durante la clase no pueden estar haciendo otro tipo de actividades diferentes a las actividades propias de la clase.</li>
                </ol>
            </li>
        </ol>
        
        <p>Las anteriores son algunas de las principales políticas que debe poner en práctica durante sus clases, cualquier duda o sugerencia con gusto será atendida.</p>
        
        <hr style="border: 2px solid #3498db; margin: 30px 0;">
        
        <h2 style="color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px;">Fechas del Ciclo Académico</h2>
        
        <h3 style="color: #34495e;">Inicio ciclo académico</h3>
        <ul>
            <li><strong>Plan Viernes/Viernes y Domingo:</strong> Viernes 22 de enero</li>
            <li><strong>Plan Sábado:</strong> Sábado 23 de enero</li>
            <li><strong>Plan Domingo:</strong> Domingo 24 de enero</li>
            <li><strong>Plan diario:</strong> Lunes 25 de enero</li>
        </ul>
        
        <h3 style="color: #34495e;">Fin del ciclo académico</h3>
        <ul>
            <li><strong>Plan Viernes/Viernes y Domingo:</strong> Viernes 18 de junio</li>
            <li><strong>Plan Sábado:</strong> Sábado 19 de junio</li>
            <li><strong>Plan Domingo:</strong> Domingo 20 de junio</li>
            <li><strong>Plan diario:</strong> Viernes 18 de junio</li>
        </ul>
        
        <p><strong>Nota:</strong> Las carreras trimestrales tendrán fechas diferentes de cierre de ciclo</p>
        
        <hr style="border: 2px solid #3498db; margin: 30px 0;">
        
        <div style="text-align: center; margin-top: 40px; padding: 20px; background-color: #f8f9fa; border-radius: 10px;">
            <p style="font-size: 16px; color: #2c3e50;"><strong>¡Éxito en este ciclo académico!</strong></p>
            <p style="color: #7f8c8d; font-size: 14px;">Facultad de Ciencias de la Salud - FACISA<br>Universidad Galileo</p>
        </div>
        
    </div>
    """
    
    return html