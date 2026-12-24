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
from pyfiberamp.dynamic import DynamicSimulation
from pyfiberamp.steady_state import SteadyStateSimulation
from pyfiberamp.fibers import YbDopedFiber

class App(QWidget):

    def __init__(self):
        super().__init__()
        self.setStyleSheet("background-color: rgb(254, 254, 252); font-size: 11px;")
        self.title = 'PowerEvolutionReflection'
        self.left = 600
        self.top = 200
        self.width = 600
        self.height = 550
        self.initUI()

    def initUI(self):
        self.setWindowTitle(self.title)
        self.setGeometry(self.left, self.top, self.width, self.height)
########################################################################################
        #Intro
        self.header = QtWidgets.QLabel("* PowerEvolutionReflection *", self)
        self.header.setStyleSheet("font-size: 12pt; color:black; font-weight: bold")
        self.header.move(15, 25)

        self.line = QtWidgets.QLabel("|\n|\n|\n|\n|\n|\n|\n|\n|\n|\n|\n|\n|\n|\n|\n", self)
        self.line.setStyleSheet("font-size: 12pt; color:orange; font-weight: bold")
        self.line.move(305, 195)

        self.introduction = QtWidgets.QLabel("* This Program demonstrates a core-pumped Ytterbium-Doped"
                                             " fiber amplifier. It investigates\n\n what happens"
                                             " if the fiber end is not angle-cleaved and we get Fresnel back-reflection"
                                             " to the amplifier.", self)
        self.introduction.setStyleSheet("color:black; font:italic")
        self.introduction.move(15, 75)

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
        self.PumpWavelength = QtWidgets.QLabel("Pump Wavelength", self)
        self.PumpWavelength.setStyleSheet("font: bold; color:darkgreen")
        self.PumpWavelength.move(325, 205)
        self.PumpWavelength.resize(200, 25)

        self.PumpWavelength = QtWidgets.QLineEdit(self)
        self.PumpWavelength.move(514, 205)
        self.PumpWavelength.setText("976e-9")
        self.PumpWavelength.setStyleSheet('QLineEdit {background-color:lightgreen}')
        self.PumpWavelength.resize(75, 25)

        self.PumpPower = QtWidgets.QLabel("Pump Power", self)
        self.PumpPower.setStyleSheet("font: bold; color:darkgreen")
        self.PumpPower.move(325, 245)
        self.PumpPower.resize(200, 25)

        self.PumpPower = QtWidgets.QLineEdit(self)
        self.PumpPower.move(514, 245)
        self.PumpPower.setText("0.6")
        self.PumpPower.setStyleSheet('QLineEdit {background-color:lightgreen}')
        self.PumpPower.resize(75, 25)

        self.SignalWaveLength = QtWidgets.QLabel("Signal Wave Length", self)
        self.SignalWaveLength.setStyleSheet("font: bold; color:darkgreen")
        self.SignalWaveLength.move(325, 285)
        self.SignalWaveLength.resize(200, 25)

        self.SignalWaveLength = QtWidgets.QLineEdit(self)
        self.SignalWaveLength.move(514, 285)
        self.SignalWaveLength.setText("1030e-9")
        self.SignalWaveLength.setStyleSheet('QLineEdit {background-color:lightgreen}')
        self.SignalWaveLength.resize(75, 25)

        self.SignalPower = QtWidgets.QLabel("Signal Power", self)
        self.SignalPower.setStyleSheet("font: bold; color:darkgreen")
        self.SignalPower.move(325, 325)
        self.SignalPower.resize(200, 25)

        self.SignalPower = QtWidgets.QLineEdit(self)
        self.SignalPower.move(514, 325)
        self.SignalPower.setText("0.05")
        self.SignalPower.setStyleSheet('QLineEdit {background-color:lightgreen}')
        self.SignalPower.resize(75, 25)

        self.EndReflectanceWithoutAngle = QtWidgets.QLabel("End Reflectance Without Angle", self)
        self.EndReflectanceWithoutAngle.setStyleSheet("font: bold; color:darkgreen")
        self.EndReflectanceWithoutAngle.move(325, 365)
        self.EndReflectanceWithoutAngle.resize(200, 25)

        self.EndReflectanceWithoutAngle = QtWidgets.QLineEdit(self)
        self.EndReflectanceWithoutAngle.move(514, 365)
        self.EndReflectanceWithoutAngle.setText("0.04")
        self.EndReflectanceWithoutAngle.setStyleSheet('QLineEdit {background-color:lightgreen}')
        self.EndReflectanceWithoutAngle.resize(75, 25)

        self.SpatialNodes = QtWidgets.QLabel("Spatial Nodes", self)
        self.SpatialNodes.setStyleSheet("font: bold; color:darkgreen")
        self.SpatialNodes.move(325, 405)
        self.SpatialNodes.resize(200, 25)

        self.SpatialNodes = QtWidgets.QLineEdit(self)
        self.SpatialNodes.move(514, 405)
        self.SpatialNodes.setText("180")
        self.SpatialNodes.setStyleSheet('QLineEdit {background-color:lightgreen}')
        self.SpatialNodes.resize(75, 25)

        self.TimeSteps = QtWidgets.QLabel("Time Steps", self)
        self.TimeSteps.setStyleSheet("font: bold; color:darkgreen")
        self.TimeSteps.move(325, 445)
        self.TimeSteps.resize(200, 25)

        self.TimeSteps  = QtWidgets.QLineEdit(self)
        self.TimeSteps.move(514, 445)
        self.TimeSteps.setText("300000")
        self.TimeSteps.setStyleSheet('QLineEdit {background-color:lightgreen}')
        self.TimeSteps.resize(75, 25)
#######################################################################################################
        button1 = QPushButton('Simulate', self)
        button1.move(515, 520)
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
        button2.move(5, 520)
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
        button4.move(125, 520)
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
                 self.PumpWavelength, self.PumpPower, self.SignalWaveLength, self.SignalPower,
                 self.EndReflectanceWithoutAngle]
        if not all(math.isfinite(float(box.text())) for box in boxes):
            return 'Inputs must be finite numbers, not nan or inf.'
        if float(self.ionNumberDensity.text()) > 9e25:
            return 'Ion Number Density must not be above 9e25! (Parameter 2)'
        for name, box in (('Pump Wavelength', self.PumpWavelength), ('Signal Wave Length', self.SignalWaveLength)):
            if not 885e-9 <= float(box.text()) <= 1140e-9:
                return name + ' must be from 885e-9 to 1140e-9 m, the range of the ytterbium spectra.'
        if float(self.EndReflectanceWithoutAngle.text()) > 1:
            return 'End Reflectance Without Angle must not be above 1!'
        for name, box, low, high in (('Spatial Nodes', self.SpatialNodes, 10, 5000),
                                     ('Time Steps', self.TimeSteps, 1, 10000000)):
            try:
                value = int(box.text())
            except ValueError:
                return name + ' must be a whole number, written without a point or exponent.'
            if not low <= value <= high:
                return '{} must be from {} to {}.'.format(name, low, high)
        return None

    def solvers_disagree(self, dynamic, steady_state):
        """Compares the output powers of the two back-reflection runs. Returns a message, or None."""
        first = dynamic.make_result_dict()
        second = steady_state.make_result_dict()
        for channel, label in (('amplified_signal', 'forward signal'), ('backreflection', 'back-reflected signal')):
            a = first[channel]['output_power']
            b = second[channel]['output_power']
            if not (math.isfinite(a) and math.isfinite(b)) or abs(a - b) > max(0.05 * abs(b), 1e-4):
                return ('Do not trust these results: the two solvers disagree on the {} output '
                        '({:.1f} mW dynamic, {:.1f} mW steady state), so at least one is wrong for these '
                        'inputs. Try values closer to the sample and default ones.'.format(label, a * 1000,
                                                                                             b * 1000))
        return None

    def grid_warning(self, simulation):
        """The dynamic solver breaks down when absorption plus loss (1/m) times the distance between two spatial
        nodes reaches 1: the pump can then be lost right after the first node. Returns a message, or None."""
        loss = simulation.channels.get_absorption() + simulation.channels.get_background_loss()
        needed = int(float(max(loss)) * simulation.fiber.length) + 2  # smallest number keeping it below 1
        if int(self.SpatialNodes.text()) >= needed:
            return None
        if needed > 5000:
            return ('This fiber is too long or too heavily doped for this program: the dynamic solver would need '
                    'at least {} spatial nodes, and the limit is 5000. Nothing was calculated.'.format(needed))
        return ('Spatial Nodes is too small for this fiber, so the dynamic solver would give wrong results. '
                'Use at least {}. Nothing was calculated.'.format(needed))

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
                    'calculation fail). The sample value is 1e25.')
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
                    "**A fiber amplifier with free-space output must be protected from back-reflections by using an "
                    "isolator or angle-cleaving the output fiber facet. In this program, we investigate what "
                    "happens if the fiber end is not angle-cleaved and we get Fresnel back-reflection to the "
                    "amplifier. Even though we are modeling a steady-state situation, we will use the dynamic "
                    "simulation algorithm to apply the reflective boundary condition.\n"
                    "**The steady-state solver then calculates the same case as a cross-check. Longer or more "
                    "heavily doped fibers need more spatial nodes. Wavelengths are in metres and powers in watts.\n"
                    "**The 5 parameters in the left side are the main parameters. Their values can be assigned with the"
                    " help of their info button next to them, also, sample parameters can be assigned to them with the "
                    "help of 'Sample Parameters' button. The 'Clear All' button only affects our 5 parameters"
                    " in the left.\n**The 7 parameters in the right are the default parameters."
                    " Change them only if you are sure of their new value. You can reset the values of the default "
                    "parameters to their default values with the help of 'Reset Default Parameters' button."
                    " Changing the default parameters may make the simulation fail, so they should be "
                    "changed slightly in their own default value's range!\n"
)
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
        self.lengthofFiber.setText("1.5")
        self.ionNumberDensity.setText("1e25")
        self.coreRadius.setText("3e-6")
        self.coreNA.setText("0.12")
        self.backgroundLoss.setText("0")

    def reset_default_parameters(self):
        self.PumpWavelength.setText("976e-9")
        self.PumpPower.setText("0.6")
        self.SignalWaveLength.setText("1030e-9")
        self.SignalPower.setText("0.05")
        self.EndReflectanceWithoutAngle.setText("0.04")
        self.SpatialNodes.setText("180")
        self.TimeSteps.setText("300000")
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
            if self.PumpWavelength.text() == '' or self.PumpPower.text() == '' or \
                    self.SignalWaveLength.text() == '' or self.EndReflectanceWithoutAngle.text() == '' or \
                    self.SpatialNodes.text() == '' or self.TimeSteps.text() == '' or self.SignalPower.text() == '':
                message = "The Default Parameters Can't be Empty!"
                input_error = 1
            elif float(self.PumpWavelength.text()) <= 0 or float(self.PumpPower.text()) <= 0 or \
                    float(self.SignalWaveLength.text()) <= 0 or float(self.EndReflectanceWithoutAngle.text()) <= 0 or \
                    float(self.SpatialNodes.text()) <= 0 or float(self.TimeSteps.text()) <= 0 or \
                    float(self.SignalPower.text()) <= 0:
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
                simulation = DynamicSimulation(max_time_steps=int(self.TimeSteps.text()), fiber=fiber)
                simulation.add_forward_pump(wl=float(self.PumpWavelength.text()), input_power=float(self.PumpPower.text()))
                simulation.add_forward_signal(wl=float(self.SignalWaveLength.text()),
                                              input_power=float(self.SignalPower.text()),
                                              channel_id='amplified_signal',
                                              reflection_target_id='backreflection',
                                              reflectance=float(self.EndReflectanceWithoutAngle.text()))
                simulation.add_backward_signal(wl=float(self.SignalWaveLength.text()),
                                               input_power=0.0,
                                               channel_id='backreflection')
                warning = self.grid_warning(simulation)
                if warning:
                    self.show_warning(warning)
                    return
                result = simulation.run(int(self.SpatialNodes.text()), dt=1e-7, stop_at_steady_state=True)
                result.plot_power_evolution()
                name_plot_window(plt.gcf(), 'With back-reflection (dynamic solver)')
                simulation_improved = DynamicSimulation(max_time_steps=int(self.TimeSteps.text()), fiber=fiber)
                simulation_improved.add_forward_pump(wl=float(self.PumpWavelength.text()), input_power=float(self.PumpPower.text()))
                simulation_improved.add_forward_signal(wl=float(self.SignalWaveLength.text()),
                                                       input_power=float(self.SignalPower.text()))
                result_improved = simulation_improved.run(int(self.SpatialNodes.text()), dt=1e-7, stop_at_steady_state=True)
                result_improved.plot_power_evolution()
                name_plot_window(plt.gcf(), 'Without back-reflection (dynamic solver)')
                simulation = SteadyStateSimulation(fiber=fiber)
                simulation.add_forward_pump(wl=float(self.PumpWavelength.text()), input_power=float(self.PumpPower.text()))
                simulation.add_forward_signal(wl=float(self.SignalWaveLength.text()),
                                              input_power=float(self.SignalPower.text()),
                                              channel_id='amplified_signal',
                                              reflection_target_id='backreflection',
                                              reflectance=float(self.EndReflectanceWithoutAngle.text()))
                simulation.add_backward_signal(wl=float(self.SignalWaveLength.text()),
                                               input_power=0.0,
                                               channel_id='backreflection')
                ss_result = simulation.run(tol=1e-7)
                ss_result.plot_power_evolution()
                name_plot_window(plt.gcf(), 'With back-reflection (steady-state solver)')

                warning = self.solvers_disagree(result, ss_result)
                if warning:
                    self.show_warning(warning)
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
