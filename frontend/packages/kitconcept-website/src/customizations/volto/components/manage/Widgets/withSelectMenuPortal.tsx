/**
 * OVERRIDE withSelectMenuPortal.tsx
 * REASON: The menu closed right after opening if the select was partly outside
 *   of the visible part of the modal: focusing the select makes the browser
 *   scroll it into view, and the event of that scroll arrives once the menu is
 *   open. Ignore the scroll events that come without any movement since then.
 * FILE: https://github.com/plone/volto/blob/19.9.0/packages/volto/src/components/manage/Widgets/withSelectMenuPortal.tsx
 * FILE VERSION: Volto 19.9.0
 * DATE: 2026-12-22
 * DEVELOPER: @sneridagh
 */
import React, {
  forwardRef,
  useCallback,
  useEffect,
  useRef,
  useState,
} from 'react';

type PortalStyle = React.CSSProperties & { left: number; top: number };

type SelectMenuProps = {
  closeMenuOnScroll?: boolean | ((event: Event) => boolean);
  onMenuOpen?: () => void;
  styles?: {
    menuPortal?: (base: PortalStyle, state: unknown) => React.CSSProperties;
    [key: string]: unknown;
  };
};

type SelectInstance = {
  select?: SelectInstance;
  controlRef?: HTMLElement;
  props?: { menuIsOpen?: boolean; onMenuClose: () => void };
};

type ScrollPosition = { left: number; top: number };

const components = new WeakMap<object, unknown>();

export default function withSelectMenuPortal<
  Props extends SelectMenuProps,
  Instance,
>(Select: React.ComponentType<Props & React.RefAttributes<Instance>>) {
  type ModalSelectComponent = React.ForwardRefExoticComponent<
    React.PropsWithoutRef<Props> & React.RefAttributes<Instance>
  >;
  const cached = components.get(Select) as ModalSelectComponent | undefined;
  if (cached) return cached;

  const ModalSelect = forwardRef<Instance, Props>((props, forwardedRef) => {
    const [modal, setModal] = useState<HTMLElement | null>(null);
    const select = useRef<SelectInstance | null>(null);
    const positions = useRef(new Map<Node, ScrollPosition>());
    const selectRef = useCallback(
      (instance: Instance | null) => {
        let inner = instance as SelectInstance | null;
        while (inner?.select) inner = inner.select;
        select.current = inner;
        setModal(inner?.controlRef?.closest<HTMLElement>('.ui.modal') ?? null);

        if (typeof forwardedRef === 'function') forwardedRef(instance);
        else if (forwardedRef) forwardedRef.current = instance;
      },
      [forwardedRef],
    );

    const { onMenuOpen } = props;
    const handleMenuOpen = useCallback(() => {
      positions.current.clear();
      let element = select.current?.controlRef?.parentElement;
      while (element) {
        positions.current.set(element, {
          left: element.scrollLeft,
          top: element.scrollTop,
        });
        element = element.parentElement;
      }
      onMenuOpen?.();
    }, [onMenuOpen]);

    useEffect(() => {
      if (!modal || props.closeMenuOnScroll !== undefined) return;
      const document = modal.ownerDocument;
      const closeOnScroll = (event: Event) => {
        const instance = select.current;
        const position =
          event.target instanceof Element &&
          positions.current.get(event.target);
        if (
          position &&
          position.left === (event.target as Element).scrollLeft &&
          position.top === (event.target as Element).scrollTop
        ) {
          // The scroll happened before the menu opened.
          return;
        }
        if (
          instance?.props?.menuIsOpen &&
          event.target instanceof Node &&
          event.target.contains(instance.controlRef ?? null)
        ) {
          instance.props.onMenuClose();
        }
      };
      document.addEventListener('scroll', closeOnScroll, true);
      return () => document.removeEventListener('scroll', closeOnScroll, true);
    }, [modal, props.closeMenuOnScroll]);

    if (!modal) return <Select {...(props as Props)} ref={selectRef} />;

    return (
      <Select
        menuPortalTarget={modal}
        menuPosition="fixed"
        menuPlacement="auto"
        menuShouldScrollIntoView={false}
        {...(props as Props)}
        onMenuOpen={handleMenuOpen}
        ref={selectRef}
        styles={{
          ...props.styles,
          menuPortal: (base: PortalStyle, state: unknown) => {
            const rect = modal.getBoundingClientRect();
            return {
              ...base,
              ...props.styles?.menuPortal?.(base, state),
              position: 'absolute',
              left: base.left - rect.left - modal.clientLeft + modal.scrollLeft,
              top: base.top - rect.top - modal.clientTop + modal.scrollTop,
            };
          },
        }}
      />
    );
  });
  ModalSelect.displayName = 'ModalSelect';
  components.set(Select, ModalSelect);
  return ModalSelect;
}
