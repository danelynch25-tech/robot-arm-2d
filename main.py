import math
import matplotlib.pyplot as plt


def forward_kinematics(theta1, theta2, L1, L2):
    x1 = L1 * math.cos(theta1)
    y1 = L1 * math.sin(theta1)
    x2 = x1 + L2 * math.cos(theta1 + theta2)
    y2 = y1 + L2 * math.sin(theta1 + theta2)
    return (x1, y1), (x2, y2)


def main():
    L1 = 1.0
    L2 = 0.8

    theta1 = math.radians(30)
    theta2 = math.radians(45)

    (x1, y1), (x2, y2) = forward_kinematics(theta1, theta2, L1, L2)

    plt.figure()
    plt.plot([0, x1, x2], [0, y1, y2], marker="o", linewidth=3)
    plt.axis("equal")
    plt.grid(True)
    plt.title("2D Robotic Arm – Baseline")
    plt.show()


if __name__ == "__main__":
    main()
