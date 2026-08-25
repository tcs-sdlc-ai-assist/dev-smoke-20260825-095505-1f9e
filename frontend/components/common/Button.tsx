import type { ButtonHTMLAttributes, PropsWithChildren } from "react";

type ButtonProps = PropsWithChildren<ButtonHTMLAttributes<HTMLButtonElement>> & {
  variant?: "primary" | "secondary" | "ghost";
};

const variants = {
  primary: "button buttonPrimary",
  secondary: "button buttonSecondary",
  ghost: "button buttonGhost",
};

export function Button({ children, className = "", variant = "primary", ...props }: ButtonProps): JSX.Element {
  return (
    <button className={`${variants[variant]} ${className}`.trim()} {...props}>
      {children}
    </button>
  );
}
