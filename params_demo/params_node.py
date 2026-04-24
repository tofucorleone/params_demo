import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import SetParametersResult

class ParamsNode(Node):
    def __init__(self):
        super().__init__('params_node')

        # Déclarer les paramètres
        self.declare_parameter('robot_name', 'Fanuc')
        self.declare_parameter('speed', 0.5)
        self.declare_parameter('max_joints', 6)
        self.declare_parameter('simulation_mode', True)
        self.declare_parameter('joint_names', ['j1','j2','j3','j4','j5','j6'])

        # Callback quand un paramètre change
        self.add_on_set_parameters_callback(self.param_callback)

        self._timer = self.create_timer(2.0, self.print_params)
        self.get_logger().info('Params Node pret !')

    def print_params(self):
        name = self.get_parameter('robot_name').value
        speed = self.get_parameter('speed').value
        joints = self.get_parameter('max_joints').value
        sim = self.get_parameter('simulation_mode').value
        self.get_logger().info(
            f'Robot: {name} | Speed: {speed} | '
            f'Joints: {joints} | Simulation: {sim}'
        )

    def param_callback(self, params):
        for p in params:
            self.get_logger().info(
                f'Parametre modifie: {p.name} = {p.value}'
            )
        return SetParametersResult(successful=True)

def main():
    rclpy.init()
    rclpy.spin(ParamsNode())
    rclpy.shutdown()

if __name__ == '__main__':
    main()
