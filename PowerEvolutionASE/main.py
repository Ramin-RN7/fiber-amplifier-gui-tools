import os
import sys
import matplotlib
# Choose the plot backend here. Left on automatic, Matplotlib 3.5.3 closes the plot windows right
# after opening them, when PyFiberAmp restores the plot settings it changed.
if 'MPLBACKEND' not in os.environ:
    matplotlib.use('Qt5Agg')
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import pyqtSlot
from pyfiberamp.steady_state import SteadyStateSimulation
from pyfiberamp.fibers import YbDopedFiber
from PyQt5.QtWidgets import QMessageBox
from PyQt5 import QtGui
import sys
from PyQt5 import QtCore
from PyQt5.QtWidgets import QApplication, QWidget, QLabel
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QMainWindow, QWidget, QPushButton, QLineEdit,QInputDialog
import re
import math
import matplotlib.pyplot as plt



class App(QWidget):

    def __init__(self):
        super().__init__()
        self.setStyleSheet("background-color: rgb(254, 254, 252); font-size: 11px;")
        self.title = 'PowerEvolutionASE'
        self.left = 600
        self.top = 200
        self.width = 600
        self.height = 500
        self.initUI()

    def initUI(self):
        self.setWindowTitle(self.title)
        self.setGeometry(self.left, self.top, self.width, self.height)
########################################################################################
        #Intro
        self.header = QtWidgets.QLabel("* PowerEvolutionASE *", self)
        self.header.setStyleSheet("font-size: 12pt; color:black; font-weight: bold")
        self.header.move(15, 25)

        self.line = QtWidgets.QLabel("|\n|\n|\n|\n|\n|\n|\n|\n|\n|\n|\n|\n|\n", self)
        self.line.setStyleSheet("font-size: 12pt; color:orange; font-weight: bold")
        self.line.move(305, 195)

        self.introduction = QtWidgets.QLabel("* This Program demonstrates a core-pumped Ytterbium-Doped"
                                             " fiber amplifier. The program calculates and plots\n\n the power evolution"
                                             " in the amplifier and the amplified spontaneous emission (ASE) spectra."
                                             , self)
        self.introduction.setStyleSheet("color:black; font:italic")
        self.introduction.move(10, 75)

        # Length
        self.lengthofFiber = QtWidgets.QLabel("1- Length of Fiber (m)", self)
        self.lengthofFiber.setStyleSheet("font: bold; color:darkblue")
        self.lengthofFiber.move(35, 205)
        self.lengthofFiber.resize(200, 25)

        self.lengthofFiber = QtWidgets.QLineEdit(self)
        self.lengthofFiber.move(220, 205)
        self.lengthofFiber.setText("")
        self.lengthofFiber.setStyleSheet('QLineEdit {background-color:lightyellow}')
        self.lengthofFiber.resize(75, 25)

        # Ion Number Density
        self.ionNumberDensity = QtWidgets.QLabel("2- Ion Number Density (m^-3)", self)
        self.ionNumberDensity.setStyleSheet("font: bold; color:darkblue")
        self.ionNumberDensity.move(35, 245)
        self.ionNumberDensity.resize(200, 25)

        self.ionNumberDensity = QtWidgets.QLineEdit(self)
        self.ionNumberDensity.move(220, 245)
        self.ionNumberDensity.setText("")
        self.ionNumberDensity.setStyleSheet('QLineEdit {background-color:lightyellow}')
        self.ionNumberDensity.resize(75, 25)

        # Core Radius
        self.coreRadius = QtWidgets.QLabel("3- Core's Radius (m)", self)
        self.coreRadius.setStyleSheet("font: bold; color:darkblue")
        self.coreRadius.move(35, 285)
        self.coreRadius.resize(200, 25)

        self.coreRadius = QtWidgets.QLineEdit(self)
        self.coreRadius.move(220, 285)
        self.coreRadius.setText("")
        self.coreRadius.setStyleSheet('QLineEdit {background-color:lightyellow}')
        self.coreRadius.resize(75, 25)

        # Core Numerical Aperture
        self.coreNA = QtWidgets.QLabel("4- Core's Numerical Aperture", self)
        self.coreNA.setStyleSheet("font: bold; color:darkblue")
        self.coreNA.move(35, 325)
        self.coreNA.resize(200, 25)

        self.coreNA = QtWidgets.QLineEdit(self)
        self.coreNA.move(220, 325)
        self.coreNA.setText("")
        self.coreNA.setStyleSheet('QLineEdit {background-color:lightyellow}')
        self.coreNA.resize(75, 25)

        # Background Loss
        self.backgroundLoss = QtWidgets.QLabel("5- Background Loss (1/m)", self)
        self.backgroundLoss.setStyleSheet("font: bold; color:darkblue")
        self.backgroundLoss.move(35, 365)
        self.backgroundLoss.resize(200, 25)

        self.backgroundLoss = QtWidgets.QLineEdit(self)
        self.backgroundLoss.move(220, 365)
        self.backgroundLoss.setText("")
        self.backgroundLoss.setStyleSheet('QLineEdit {background-color:lightyellow}')
        self.backgroundLoss.resize(75, 25)

#######################################################################################################
        self.forwardsignalwavelength = QtWidgets.QLabel("Forward Signal Wave Length", self)
        self.forwardsignalwavelength.setStyleSheet("font: bold; color:darkgreen")
        self.forwardsignalwavelength.move(325, 205)
        self.forwardsignalwavelength.resize(200, 25)

        self.forwardsignalwavelength = QtWidgets.QLineEdit(self)
        self.forwardsignalwavelength.move(514, 205)
        self.forwardsignalwavelength.setText("1035e-9")
        self.forwardsignalwavelength.setStyleSheet('QLineEdit {background-color:lightgreen}')
        self.forwardsignalwavelength.resize(75, 25)

        self.forwardsignalinputpower = QtWidgets.QLabel("Forward Signal Input Power", self)
        self.forwardsignalinputpower.setStyleSheet("font: bold; color:darkgreen")
        self.forwardsignalinputpower.move(325, 245)
        self.forwardsignalinputpower.resize(200, 25)

        self.forwardsignalinputpower = QtWidgets.QLineEdit(self)
        self.forwardsignalinputpower.move(514, 245)
        self.forwardsignalinputpower.setText("2e-3")
        self.forwardsignalinputpower.setStyleSheet('QLineEdit {background-color:lightgreen}')
        self.forwardsignalinputpower.resize(75, 25)

        self.forwardpumpwavelength = QtWidgets.QLabel("Forward Pump Wave Length", self)
        self.forwardpumpwavelength.setStyleSheet("font: bold; color:darkgreen")
        self.forwardpumpwavelength.move(325, 285)
        self.forwardpumpwavelength.resize(200, 25)

        self.forwardpumpwavelength = QtWidgets.QLineEdit(self)
        self.forwardpumpwavelength.move(514, 285)
        self.forwardpumpwavelength.setText("976e-9")
        self.forwardpumpwavelength.setStyleSheet('QLineEdit {background-color:lightgreen}')
        self.forwardpumpwavelength.resize(75, 25)

        self.forwardpumpinputpower = QtWidgets.QLabel("Forward Pump Input Power", self)
        self.forwardpumpinputpower.setStyleSheet("font: bold; color:darkgreen")
        self.forwardpumpinputpower.move(325, 325)
        self.forwardpumpinputpower.resize(200, 25)

        self.forwardpumpinputpower = QtWidgets.QLineEdit(self)
        self.forwardpumpinputpower.move(514, 325)
        self.forwardpumpinputpower.setText("300e-3")
        self.forwardpumpinputpower.setStyleSheet('QLineEdit {background-color:lightgreen}')
        self.forwardpumpinputpower.resize(75, 25)

        self.aseshortestwavelength = QtWidgets.QLabel("ASE Shortest Wave Length", self)
        self.aseshortestwavelength.setStyleSheet("font: bold; color:darkgreen")
        self.aseshortestwavelength.move(325, 365)
        self.aseshortestwavelength.resize(200, 25)

        self.aseshortestwavelength = QtWidgets.QLineEdit(self)
        self.aseshortestwavelength.move(514, 365)
        self.aseshortestwavelength.setText("1000e-9")
        self.aseshortestwavelength.setStyleSheet('QLineEdit {background-color:lightgreen}')
        self.aseshortestwavelength.resize(75, 25)

        self.aselongestwavelength = QtWidgets.QLabel("ASE Longest Wave Length", self)
        self.aselongestwavelength.setStyleSheet("font: bold; color:darkgreen")
        self.aselongestwavelength.move(325, 405)
        self.aselongestwavelength.resize(200, 25)

        self.aselongestwavelength = QtWidgets.QLineEdit(self)
        self.aselongestwavelength.move(514, 405)
        self.aselongestwavelength.setText("1080e-9")
        self.aselongestwavelength.setStyleSheet('QLineEdit {background-color:lightgreen}')
        self.aselongestwavelength.resize(75, 25)
#######################################################################################################
        button1 = QPushButton('Simulate', self)
        button1.move(515, 470)
        button1.setStyleSheet("QPushButton"
                             "{"
                             "background-color : lightgreen;"
                             "}"
                             "QPushButton::pressed"
                             "{"
                             "background-color : green;"
                             "}"
                             )

        button1.setIcon(self.style().standardIcon(QtWidgets.QStyle.SP_DialogApplyButton))
        button1.clicked.connect(self.on_click)



        button2 = QPushButton('Sample Parameters', self)
        button2.move(5, 470)
        button2.setStyleSheet("QPushButton"
                             "{"
                             "background-color : lightyellow;"
                             "}"
                             "QPushButton::pressed"
                             "{"
                             "background-color : grey;"
                             "}"
                             )
        button2.clicked.connect(self.sample_parameters)

        button3 = QPushButton('About', self)
        button3.move(515, 5)
        button3.setStyleSheet("QPushButton"
                              "{"
                              "background-color : lightgrey;"
                              "}"
                              "QPushButton::pressed"
                              "{"
                              "background-color : grey;"
                              "}"
                              )
        button3.setIcon(self.style().standardIcon(QtWidgets.QStyle.SP_MessageBoxInformation))
        button3.clicked.connect(self.show_about)

        button4 = QPushButton('Clear All', self)
        button4.move(125, 470)
        button4.setStyleSheet("QPushButton"
                              "{"
                              "background-color : lightyellow;"
                              "}"
                              "QPushButton::pressed"
                              "{"
                              "background-color : grey;"
                              "}"
                              )
        button4.clicked.connect(self.clear_parameters)

        button5 = QPushButton('', self)
        button5.move(5, 207)
        button5.setStyleSheet("QPushButton"
                              "{"
                              "background-color : lightblue;"
                              "}"
                              "QPushButton::pressed"
                              "{"
                              "background-color : grey;"
                              "}"
                              )
        button5.setIcon(self.style().standardIcon(QtWidgets.QStyle.SP_MessageBoxInformation))
        button5.clicked.connect(self.show_info1)

        button6 = QPushButton('', self)
        button6.move(5, 247)
        button6.setStyleSheet("QPushButton"
                              "{"
                              "background-color : lightblue;"
                              "}"
                              "QPushButton::pressed"
                              "{"
                              "background-color : grey;"
                              "}"
                              )
        button6.setIcon(self.style().standardIcon(QtWidgets.QStyle.SP_MessageBoxInformation))
        button6.clicked.connect(self.show_info2)

        button7 = QPushButton('', self)
        button7.move(5, 287)
        button7.setStyleSheet("QPushButton"
                              "{"
                              "background-color : lightblue;"
                              "}"
                              "QPushButton::pressed"
                              "{"
                              "background-color : grey;"
                              "}"
                              )
        button7.setIcon(self.style().standardIcon(QtWidgets.QStyle.SP_MessageBoxInformation))
        button7.clicked.connect(self.show_info3)

        button8 = QPushButton('', self)
        button8.move(5, 327)
        button8.setStyleSheet("QPushButton"
                              "{"
                              "background-color : lightblue;"
                              "}"
                              "QPushButton::pressed"
                              "{"
                              "background-color : grey;"
                              "}"
                              )
        button8.setIcon(self.style().standardIcon(QtWidgets.QStyle.SP_MessageBoxInformation))
        button8.clicked.connect(self.show_info4)

        button9 = QPushButton('', self)
        button9.move(5, 367)
        button9.setStyleSheet("QPushButton"
                              "{"
                              "background-color : lightblue;"
                              "}"
                              "QPushButton::pressed"
                              "{"
                              "background-color : grey;"
                              "}"
                              )
        button9.setIcon(self.style().standardIcon(QtWidgets.QStyle.SP_MessageBoxInformation))
        button9.clicked.connect(self.show_info5)

        button10 = QPushButton('Information', self)
        button10.move(505, 167)
        button10.setStyleSheet("QPushButton"
                              "{"
                              "background-color : lightgrey;"
                              "}"
                              "QPushButton::pressed"
                              "{"
                              "background-color : grey;"
                              "}"
                              )
        button10.setIcon(self.style().standardIcon(QtWidgets.QStyle.SP_MessageBoxInformation))
        button10.clicked.connect(self.show_totalinfo)

        button11 = QPushButton('Reset Default Parameters', self)
        button11.move(365, 167)
        button11.setStyleSheet("QPushButton"
                              "{"
                              "background-color : lightgreen;"
                              "}"
                              "QPushButton::pressed"
                              "{"
                              "background-color : darkgreen;"
                              "}"
                              )
        button11.clicked.connect(self.reset_default_parameters)


############################################################################################################

        self.show()
        move_onto_screen(self)

    def check_ranges(self):
        """Further input checks, run after the basic ones. Returns a message, or None if all is well."""
        boxes = [self.lengthofFiber, self.ionNumberDensity, self.coreRadius, self.coreNA, self.backgroundLoss,
                 self.forwardsignalwavelength, self.forwardsignalinputpower, self.forwardpumpwavelength,
                 self.forwardpumpinputpower, self.aseshortestwavelength, self.aselongestwavelength]
        if not all(math.isfinite(float(box.text())) for box in boxes):
            return 'Inputs must be finite numbers, not nan or inf.'
        if float(self.ionNumberDensity.text()) > 9e25:
            return 'Ion Number Density must not be above 9e25! (Parameter 2)'
        if float(self.lengthofFiber.text()) * float(self.ionNumberDensity.text()) > 2.001e27:  # 100 m at 2e25 still passes
            return ('This fiber is too long or too heavily doped for this program: length times ion number '
                    'density must not be above 2e27 (for example 100 m at 2e25). Much more than that can '
                    'use up all the memory.')
        for name, box in (('Forward Signal Wave Length', self.forwardsignalwavelength),
                          ('Forward Pump Wave Length', self.forwardpumpwavelength),
                          ('ASE Shortest Wave Length', self.aseshortestwavelength),
                          ('ASE Longest Wave Length', self.aselongestwavelength)):
            if not 885e-9 <= float(box.text()) <= 1140e-9:
                return name + ' must be from 885e-9 to 1140e-9 m, the range of the ytterbium spectra.'
        if float(self.aseshortestwavelength.text()) >= float(self.aselongestwavelength.text()):
            return 'ASE Shortest Wave Length must be smaller than ASE Longest Wave Length!'
        return None

    def show_warning(self, message):
        msg = QMessageBox()
        msg.setWindowTitle("Attention")
        msg.setText(message)
        msg.setIcon(QMessageBox.Warning)
        msg.exec_()

    @pyqtSlot()

    def show_info1(self):
        msg = QMessageBox()
        msg.setWindowTitle("Length of Fiber")
        msg.setText('Length of the fiber should be a positive number. The unit is Meter!')
        msg.setIcon(QMessageBox.Information)
        msg.exec_()

    def show_info2(self):
        msg = QMessageBox()
        msg.setWindowTitle("Ion Number Density")
        msg.setText('Number of ytterbium ions per cubic metre in the doped core. Together with the fiber length it '
                    'shapes the gain. Use a positive value up to 9e25 (very high values can make the '
                    'calculation fail). The sample value is 2e25.')
        msg.setIcon(QMessageBox.Information)
        msg.exec_()

    def show_info3(self):
        msg = QMessageBox()
        msg.setWindowTitle("Core's Radius")
        msg.setText('Radius of the doped core in metres (half the core diameter). '
                    'The sample value is 3e-6 m, a core of 6 μm diameter.')
        msg.setIcon(QMessageBox.Information)
        msg.exec_()

    def show_info4(self):
        msg = QMessageBox()
        msg.setWindowTitle("Core's Numerical Aperture")
        msg.setText('Numerical aperture (NA) of the core. It follows from the refractive indices of core and cladding '
                    'and sets the range of angles the fiber can guide. The sample value is 0.12.')
        msg.setIcon(QMessageBox.Information)
        msg.exec_()

    def show_info5(self):
        msg = QMessageBox()
        msg.setWindowTitle("Background Loss")
        msg.setText('Loss of the fiber apart from the dopant absorption. Enter it as a linear loss coefficient in 1/m, '
                    'which is what PyFiberAmp expects (not dB/m or dB/km). To convert from dB/km, multiply by '
                    '0.00023. Use 0 to neglect it.')
        msg.setIcon(QMessageBox.Information)
        msg.exec_()

    def show_totalinfo(self):
        msg = QMessageBox()
        msg.setWindowTitle("Information")
        msg.setText("**This Simulation is a steady state simulation using Giles model without Raman scattering.\n"
                    "**Wavelengths are in metres and powers in watts.\n"
                    "**The 5 parameters in the left side are the main parameters. Their values can be assigned with the "
                    "help of their info button next to them, also, sample parameters can be assigned to them with the "
                    "help of 'Sample Parameters' button. The 'Clear All' button only affects our 5 parameters"
                    " in the left.\n**The 6 parameters in the right are the default parameters."
                    " Change them only if you are sure of their new value. You can reset the values of the default "
                    "parameters to their default values with the help of 'Reset Default Parameters' button."
                    " Changing the default parameters may make the simulation fail, so they should be "
                    "changed slightly in their own default value's range!")
        msg.setIcon(QMessageBox.Information)
        msg.exec_()

    def show_about(self):
        msg = QMessageBox()
        msg.setWindowTitle("About")
        msg.setText('PyFiberAmp is an open-source rate equation simulation library for rare-earth-doped '
                    'fiber amplifiers and fiber lasers partly based on the Giles model.\nIf you need more information '
                    ' about the library itself and its functions, you can visit https://www.pyfiberamp.com/.\n\n\n'
                    '\t\t\t\t\t\t\t*Ramin Nassiri*')
        msg.setIcon(QMessageBox.Information)
        msg.exec_()

    def clear_parameters(self):
        self.lengthofFiber.setText("")
        self.ionNumberDensity.setText("")
        self.coreRadius.setText("")
        self.coreNA.setText("")
        self.backgroundLoss.setText("")

    def sample_parameters(self):
        self.lengthofFiber.setText("2.5")
        self.ionNumberDensity.setText("2e25")
        self.coreRadius.setText("3e-6")
        self.coreNA.setText("0.12")
        self.backgroundLoss.setText("0")

    def reset_default_parameters(self):
        self.forwardsignalwavelength.setText("1035e-9")
        self.forwardsignalinputpower.setText("2e-3")
        self.forwardpumpwavelength.setText("976e-9")
        self.forwardpumpinputpower.setText("300e-3")
        self.aseshortestwavelength.setText("1000e-9")
        self.aselongestwavelength.setText("1080e-9")

    def on_click(self):
        input_error = 0
        # Error Handling
        try:
            if self.lengthofFiber.text() == '':
                message = 'Length of Fiber Input is Empty! (Parameter 1)'
                input_error = 1
            elif float(self.lengthofFiber.text()) <= 0:
                message = 'Length of Fiber Input can Only be > 0 ! (Parameter 1)'
                input_error = 1
        except ValueError:
            message = 'Length of Fiber Input Can Only Be a Number! (Parameter 1)'
            input_error = 1

        try:
            if self.ionNumberDensity.text() == '':
                message = 'Ion Number Density Input is Empty! (Parameter 2)'
                input_error = 1
            elif float(self.ionNumberDensity.text()) <= 0:
                message = 'Ion Number Density Input can Only be > 0 ! (Parameter 2)'
                input_error = 1
        except ValueError:
            message = 'Ion Number Density Input Can Only Be a Number! (Parameter 2)'
            input_error = 1

        try:
            if self.coreRadius.text() == '':
                message = 'Core Radius Input is Empty! (Parameter 3)'
                input_error = 1
            elif float(self.coreRadius.text()) <= 0:
                message = 'Core Radius Input can Only be > 0 ! (Parameter 3)'
                input_error = 1
        except ValueError:
            message = 'Core Radius Input Can Only Be a Number! (Parameter 3)'
            input_error = 1

        try:
            if self.coreNA.text() == '':
                message = 'Core Numerical Aperture Input is Empty! (Parameter 4)'
                input_error = 1
            elif float(self.coreNA.text()) <= 0:
                message = 'Core Numerical Aperture Input can Only be > 0 ! (Parameter 4)'
                input_error = 1
        except ValueError:
            message = 'Core Numerical Aperture Input Can Only Be a Number! (Parameter 4)'
            input_error = 1

        try:
            if self.backgroundLoss.text() == '':
                message = 'Background Loss Input is Empty! (Parameter 5)'
                input_error = 1
            elif float(self.backgroundLoss.text()) < 0:
                message = 'Background Loss Input can Only be >= 0 ! (Parameter 5)'
                input_error = 1
        except ValueError:
            message = 'Background Loss Input Can Only Be a Number! (Parameter 5)'
            input_error = 1

        try:
            if self.forwardsignalwavelength.text() == '' or self.forwardsignalinputpower.text() == '' or \
                    self.forwardpumpwavelength.text() == '' or self.forwardpumpinputpower.text() == '' or \
                    self.aseshortestwavelength.text() == '' or self.aselongestwavelength.text() == '':
                message = "The Default Parameters Can't be Empty!"
                input_error = 1
            elif float(self.forwardsignalwavelength.text()) <= 0 or float(self.forwardsignalinputpower.text()) <= 0 or \
                    float(self.forwardpumpwavelength.text()) <= 0 or float(self.forwardpumpinputpower.text()) <= 0 or \
                    float(self.aseshortestwavelength.text()) <= 0 or float(self.aselongestwavelength.text()) <= 0:
                message = 'The Default Parameters can Only be > 0 !'
                input_error = 1
        except ValueError:
            message = 'Default Parameter Values Can Only Be Numbers!'
            input_error = 1

        if input_error == 0:
            message = self.check_ranges()
            if message:
                input_error = 1

        if input_error == 0:

            msg = QMessageBox()
            msg.setWindowTitle("Attention")
            msg.setText('Simulation May Take a long time. Press OK and Be Patient!')
            msg.setIcon(QMessageBox.Information)
            msg.exec_()

            try:
                fiber = YbDopedFiber(length=float(self.lengthofFiber.text()),
                                     core_radius=float(self.coreRadius.text()),
                                     ion_number_density=float(self.ionNumberDensity.text()),
                                     background_loss=float(self.backgroundLoss.text()),
                                     core_na=float(self.coreNA.text()))

                simulation = SteadyStateSimulation(fiber=fiber)
                simulation.add_forward_signal(wl=float(self.forwardsignalwavelength.text()),
                                              input_power=float(self.forwardsignalinputpower.text()))
                simulation.add_forward_pump(wl=float(self.forwardpumpwavelength.text()),
                                            input_power=float(self.forwardpumpinputpower.text()))
                simulation.add_ase(wl_start=float(self.aseshortestwavelength.text()),
                                   wl_end=float(self.aselongestwavelength.text()), n_bins=80)

                result = simulation.run(tol=1e-5)
                result.plot()
                for number, title in zip(plt.get_fignums()[-2:], ('Power along the fiber', 'ASE spectra')):
                    name_plot_window(plt.figure(number), title)
            except Exception as error:
                self.show_warning('The calculation failed, so do not use any plot from this run. '
                                  'Try values closer to the sample and default ones.\n\n'
                                  '{}: {}'.format(type(error).__name__, error))
        else:
            self.show_warning(message)
###################################################################################

def move_onto_screen(window):
    """Moves a window so that it lies inside the visible part of the screen, as far as its size allows."""
    area = window.screen().availableGeometry()  # the screen without the taskbar
    frame = window.frameGeometry()
    window.move(max(area.x(), min(frame.x(), area.x() + area.width() - frame.width())),
                max(area.y(), min(frame.y(), area.y() + area.height() - frame.height())))


def name_plot_window(figure, title):
    """Gives a plot window its title, and shrinks and moves it if it does not fit on the screen.

    Display scaling leaves less room: a 1920 x 1080 screen at 150 % is only 1280 x 720 for programs."""
    figure.canvas.manager.set_window_title(title)
    window = getattr(figure.canvas.manager, "window", None)
    if window is None:  # drawing without a screen, as the tests do
        return
    area = window.screen().availableGeometry()
    frame, inner = window.frameGeometry(), window.geometry()
    window.resize(min(inner.width(), area.width() - (frame.width() - inner.width())),
                  min(inner.height(), area.height() - (frame.height() - inner.height())))
    move_onto_screen(window)


def create_application():
    """The Qt application, scaled together with the display (Windows at 125-200 %).

    The windows place everything at fixed pixel positions. Without this, only some parts grow with the display
    scaling, and they cover each other."""
    QApplication.setHighDpiScaleFactorRoundingPolicy(QtCore.Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    QApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling)
    QApplication.setAttribute(QtCore.Qt.AA_UseHighDpiPixmaps)
    return QApplication(sys.argv)


if __name__ == '__main__':
    app = create_application()
    ex = App()
    sys.exit(app.exec_())
